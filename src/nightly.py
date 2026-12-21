import fcntl
import json
import os
from contextlib import contextmanager
from datetime import datetime, timezone

from src.config import MEMORY_DIR, RUNS_DIR, TRANSCRIPTS_DIR
from src.evaluation import format_summary, load_questions, run_eval, summarize
from src.safety import scan_for_secrets
from src.snapshots import MemorySnapshots
from src.transcripts import SessionTranscriptLoader, Transcript
from src.workflows import Workflow


class DreamFailed(Exception):
    """The run was rolled back. The message says why."""


class NightlyDream:
    """One unattended dream run: pick the new sessions, dream, check the result,
    and keep it only if it passes. Each step is one method, in run order."""

    def __init__(self, gate: bool = False, tolerance: int = 0, max_concurrency: int = 5):
        self.gate = gate              # run the eval and roll back if it got worse
        self.tolerance = tolerance    # extra misses the gate accepts (the eval is noisy)
        self.state_file = RUNS_DIR / "dream_state.json"
        self.lock_file = RUNS_DIR / "dream.lock"
        self.snaps = MemorySnapshots(MEMORY_DIR)
        self.workflow = Workflow(memory_dir=str(MEMORY_DIR), max_concurrency=max_concurrency)

    def run(self, max_new: int | None = None, dry_run: bool = False) -> None:
        with self.lock():
            state = self.load_state()
            new = self.new_sessions(state, max_new)
            if not new:
                print("Nothing new to dream about.")
                return
            print(f"{len(new)} new session(s): {[t.id for t in new]}")
            if dry_run:
                return

            before = self.snapshot_before()
            ok, failed = self.dream(new, before)
            label = f"{len(ok)} session(s), {ok[0]} .. {ok[-1]}"
            self.check_secrets(before)
            if self.gate:
                state["last_eval"] = self.check_eval(state.get("last_eval"), before, label)
            self.keep(state, ok, before, label)
            if failed:
                print(f"will retry next run: {sorted(failed)}")

    # --- steps, in run order ---

    @contextmanager
    def lock(self):
        """One dream at a time (cron + a manual run would race on memory).
        flock is released by the OS even if we crash, unlike a plain lockfile."""
        RUNS_DIR.mkdir(exist_ok=True)
        with open(self.lock_file, "w") as f:
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise DreamFailed("Another dream run is in progress.")
            yield

    def load_state(self) -> dict:
        if self.state_file.exists():
            return json.loads(self.state_file.read_text())
        return {"processed": {}}

    def new_sessions(self, state: dict, max_new: int | None) -> list[Transcript]:
        """Sessions not dreamed about yet, oldest first."""
        transcripts = SessionTranscriptLoader(TRANSCRIPTS_DIR).load()
        new = [t for t in transcripts if t.id not in state["processed"]]
        return new[:max_new] if max_new else new

    def snapshot_before(self) -> str:
        """Commit memory as it is now, including any manual edits, so we can roll back."""
        self.snaps.init()
        self.snaps.snapshot("manual edits since last dream")
        return self.snaps.head()

    def dream(self, new: list[Transcript], before: str) -> tuple[list[str], set[str]]:
        result = self.workflow.run(new)
        failed = set(result["failed"])
        for sid, error in result["failed"].items():
            print(f"analyzer failed on {sid}: {error[:500]}")
        ok = [t.id for t in new if t.id not in failed]
        # roll back only if every analyzer failed; failed sessions are retried next run
        if not ok:
            self.snaps.restore(before, "every analyzer failed")
            raise DreamFailed("Every analyzer failed. Memory rolled back.")
        return ok, failed

    def check_secrets(self, before: str) -> None:
        """Roll back if a key, token or password leaked into memory."""
        leaks = scan_for_secrets(MEMORY_DIR)
        if leaks:
            for path, kind in leaks:
                print(f"possible {kind} in {path}")
            self.snaps.restore(before, "secret scan failed")
            raise DreamFailed("Secret scan failed. Memory rolled back.")

    def check_eval(self, baseline: dict | None, before: str, label: str) -> dict:
        """New memory must answer the fixed questions at least as well as last night."""
        score = summarize(run_eval("dreamed", str(MEMORY_DIR), load_questions()))
        print(f"eval:     {format_summary(score)}  missed {score['missed']}")
        if baseline:
            print(f"baseline: {format_summary(baseline)}  missed {baseline['missed']}")
        if baseline and self.regressed(score, baseline):
            # keep the bad memory in history so you can diff it, then roll back
            rejected = self.snaps.snapshot(f"REJECTED dream: {label}") or before
            self.snaps.restore(before, f"eval gate rejected {rejected}")
            raise DreamFailed(f"Eval gate failed: rolled back to {before}. Inspect with:\n"
                              f"  git --git-dir=memory.git diff {before} {rejected}")
        return score

    def regressed(self, score: dict, baseline: dict) -> bool:
        """Worse than the last accepted night: fewer correct answers, or more stale ones."""
        return (score["correct"] < baseline["correct"] - self.tolerance
                or score["stale"] > baseline["stale"] + self.tolerance)

    def keep(self, state: dict, ok: list[str], before: str, label: str) -> None:
        """Snapshot the new memory and mark its sessions as processed."""
        sha = self.snaps.snapshot(f"dream: {label}")
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        state["processed"].update({sid: now for sid in ok})
        tmp = self.state_file.with_suffix(".tmp")
        tmp.write_text(json.dumps(state, indent=2))
        os.replace(tmp, self.state_file)  # atomic: a crash never leaves half a file
        print(f"snapshot {sha} (was {before})")
        print(self.snaps.diff_stat(before))
