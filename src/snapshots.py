import subprocess
from pathlib import Path


class MemorySnapshots:
    """Git history for a memory folder."""

    def __init__(self, memory_dir: str | Path):
        self.memory_dir = Path(memory_dir).resolve()
        self.git_dir = self.memory_dir.with_name(self.memory_dir.name + ".git")

    def _git(self, *args: str) -> str:
        out = subprocess.run(
            ["git", f"--git-dir={self.git_dir}", f"--work-tree={self.memory_dir}", *args],
            check=True, capture_output=True, text=True,
        )
        return out.stdout.strip()

    def init(self) -> None:
        if self.git_dir.exists():
            return
        self.memory_dir.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "--bare", "--quiet", str(self.git_dir)], check=True)
        self._git("config", "user.name", "dreamer")
        self._git("config", "user.email", "dreamer@localhost")
        self._git("commit", "--quiet", "--allow-empty", "-m", "init")
        self.snapshot("baseline: memory before versioning")

    def head(self) -> str:
        return self._git("rev-parse", "--short", "HEAD")

    def snapshot(self, message: str) -> str | None:
        """Commit the folder as it is now. Returns the short sha, or None if nothing changed."""
        self._git("add", "--all")
        if not self._git("status", "--porcelain"):
            return None
        self._git("commit", "--quiet", "-m", message)
        return self.head()

    def restore(self, ref: str, reason: str) -> str | None:
        """Make the folder look exactly like `ref`, then record that as a NEW commit.
        History is append-only: a rollback is itself a version you can roll back."""
        self._git("read-tree", "-u", "--reset", ref)
        self._git("clean", "-fdq")
        return self.snapshot(f"restore {ref}: {reason}")

    def history(self, n: int = 10) -> str:
        return self._git("log", f"-{n}", "--format=%h  %ad  %s", "--date=format:%Y-%m-%d %H:%M")

    def diff_stat(self, since: str) -> str:
        return self._git("diff", "--stat", since, "HEAD")