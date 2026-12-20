"""Section 12: fixed workflow vs agentic lead, each dreaming from an empty memory,
then scored with the same eval. Spends API calls: two full dreams plus the eval twice.

Uses data/memory itself: it is wiped before each setup, but every state is committed
to data/memory.git first, so each setup's memory stays in history for diffing."""
import argparse
import json
import shutil
import time
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.callbacks import get_usage_metadata_callback

from dream import MEMORY_DIR, acquire_lock, load_transcripts
from src.evaluation import format_summary, load_questions, run_eval, summarize
from src.snapshots import MemorySnapshots
from src.workflows import AgenticWorkflow, Workflow

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "data" / "eval" / "compare.json"
WORKFLOWS = {
    "fixed": lambda: Workflow(memory_dir=str(MEMORY_DIR), max_concurrency=5),
    "agentic": lambda: AgenticWorkflow(memory_dir=str(MEMORY_DIR)),
}


def dream(name: str, transcripts) -> dict:
    """Run one workflow into the (empty) memory folder and measure time and tokens."""
    start = time.monotonic()
    with get_usage_metadata_callback() as usage:  # counts every model call inside, nested agents too
        result = WORKFLOWS[name]().run(transcripts)
    tokens = {model: {"input": u["input_tokens"], "output": u["output_tokens"]}
              for model, u in usage.usage_metadata.items()}
    return {"setup": name,
            "seconds": round(time.monotonic() - start),
            "dream_tokens": tokens,
            "failed": result["failed"],
            "files": len(list(MEMORY_DIR.glob("**/*.md"))),
            "plan": result.get("plan")}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--setups", nargs="+", choices=list(WORKFLOWS), default=list(WORKFLOWS))
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    _lock = acquire_lock()  # same lock as dream.py: never wipe memory under a nightly run

    snaps = MemorySnapshots(MEMORY_DIR)
    snaps.init()
    snaps.snapshot("before lead comparison")
    transcripts = load_transcripts()
    questions = load_questions()
    report = []
    for name in args.setups:
        shutil.rmtree(MEMORY_DIR)  # start empty; the old memory is safe in git
        MEMORY_DIR.mkdir()
        print(f"dreaming with the {name} lead...")
        row = dream(name, transcripts)
        row["snapshot"] = snaps.snapshot(f"compare: {name} lead, all sessions from empty")
        row["eval"] = summarize(run_eval(name, str(MEMORY_DIR), questions))
        report.append(row)

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, indent=2))
    for r in report:
        total = sum(t["input"] + t["output"] for t in r["dream_tokens"].values())
        print(f"{r['setup']:8} {format_summary(r['eval'])}  missed {r['eval']['missed']}")
        print(f"{'':8} dream: {r['seconds']}s, {total:,} tokens, {r['files']} files, "
              f"failed {r['failed']}, snapshot {r['snapshot']}")
        if r["plan"]:
            print(f"{'':8} plan: {r['plan']}")
    print(f"report: {REPORT}")


if __name__ == "__main__":
    main()
