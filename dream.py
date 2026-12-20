import argparse
import fcntl
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from src.evaluation import format_summary, load_questions, run_eval, summarize
from src.safety import scan_for_secrets
from src.snapshots import MemorySnapshots
from src.transcripts import CookbookTranscriptLoader, Transcript
from src.workflows import AgenticWorkflow, Workflow

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
MEMORY_DIR = DATA / "memory"
TRANSCRIPTS_DIR = DATA / "cookbook" / "transcripts"
STATE_FILE = DATA / "dream_state.json"
LOCK_FILE = DATA / "dream.lock"


def acquire_lock():
    """One dream at a time (cron + a manual run would race on memory).
    flock is released by the OS even if we crash, unlike a plain lockfile."""
    lock = open(LOCK_FILE, "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit("Another dream run is in progress.")
    return lock


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"processed": {}}


def save_state(state: dict) -> None:
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2))
    os.replace(tmp, STATE_FILE)


def load_transcripts() -> list[Transcript]:
    """All transcripts, oldest first (the loader sorts by created_at)."""
    return CookbookTranscriptLoader(TRANSCRIPTS_DIR).load()


def regressed(score: dict, baseline: dict, tolerance: int) -> bool:
    """Worse than last accepted night: fewer correct answers, or more stale ones."""
    return (score["correct"] < baseline["correct"] - tolerance
            or score["stale"] > baseline["stale"] + tolerance)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-new", type=int, help="process at most N new sessions, oldest first")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--lead", choices=["fixed", "agentic"], default="fixed",
                        help="fixed: code plans the run; agentic: a lead agent plans it")
    parser.add_argument("--gate", action="store_true",
                        help="run the eval on the new memory and roll back if it scores worse than last time")
    parser.add_argument("--tolerance", type=int, default=0,
                        help="how many extra misses the gate accepts (the eval is a bit noisy)")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")  # cron has no shell env, so no ANTHROPIC_API_KEY unless we load it
    _lock = acquire_lock()

    state = load_state()
    transcripts = load_transcripts()
    new = [t for t in transcripts if t.id not in state["processed"]]
    if args.max_new:
        new = new[: args.max_new]
    if not new:
        print("Nothing new to dream about.")
        return
    print(f"{len(new)} new session(s): {[t.id for t in new]}")
    if args.dry_run:
        return

    snaps = MemorySnapshots(MEMORY_DIR)
    snaps.init()
    snaps.snapshot("manual edits since last dream") # making sure we record any manual edits that could have been made before we run the workflow
    before = snaps.head()

    if args.lead == "agentic":
        workflow = AgenticWorkflow(memory_dir=str(MEMORY_DIR))
    else:
        workflow = Workflow(memory_dir=str(MEMORY_DIR), max_concurrency=5)
    result = workflow.run(new)
    if args.lead == "agentic":
        print(f"lead plan: {result['plan']}")
        if result["organizer_forced"]:
            print("lead stopped before organizing; organizer ran as a safety net")

    failed = set(result["failed"])
    ok = [t.id for t in new if t.id not in failed]
    # restore only if every analyzer failed; failed sessions are retried next run
    if not ok:
        print(snaps.restore(before, "every analyzer failed"))
        sys.exit(1)

    # restore if leaks are found, so we don't leave secrets in memory
    leaks = scan_for_secrets(MEMORY_DIR)
    if leaks:
        for path, kind in leaks:
            print(f"possible {kind} in {path}")
        snaps.restore(before, "secret scan failed")
        sys.exit(1)

    label = f"{len(ok)} session(s), {ok[0]} .. {ok[-1]} ({args.lead} lead)"

    # eval gate: memory must answer the fixed questions at least as well as last night
    if args.gate:
        score = summarize(run_eval("dreamed", str(MEMORY_DIR), load_questions()))
        baseline = state.get("last_eval")
        print(f"eval:     {format_summary(score)}  missed {score['missed']}")
        if baseline:
            print(f"baseline: {format_summary(baseline)}  missed {baseline['missed']}")
        if baseline and regressed(score, baseline, args.tolerance):
            # keep the bad memory in history so you can diff it, then roll back
            rejected = snaps.snapshot(f"REJECTED dream: {label}") or before
            snaps.restore(before, f"eval gate rejected {rejected}")
            print(f"eval gate failed: rolled back to {before}. Inspect with:\n"
                  f"  git --git-dir=data/memory.git diff {before} {rejected}")
            sys.exit(1)
        state["last_eval"] = score

    sha = snaps.snapshot(f"dream: {label}")
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    state["processed"].update({sid: now for sid in ok})
    save_state(state)

    print(f"snapshot {sha} (was {before})")
    print(snaps.diff_stat(before))
    if failed:
        print(f"will retry next run: {sorted(failed)}")


if __name__ == "__main__":
    main()