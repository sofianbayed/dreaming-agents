import re
import threading
from pathlib import Path
from langchain_core.tools import BaseTool, ToolException, tool


class MemoryStore:

    def __init__(self, root: Path | str, read_only: bool = False):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.read_only = read_only
        self._lock = threading.Lock()

    def _path(self, path: str) -> Path:
        full = (self.root / path).resolve()
        if not full.is_relative_to(self.root):
            raise ToolException(f"{path} is outside the memory folder.")
        return full

    def read(self, path: str) -> str:
        """Read a memory file.

        Args:
            path: File path inside the memory folder, e.g. "_index.md".
        """
        full = self._path(path)
        if not full.is_file():
            raise ToolException(f"No file at {path}.")
        return full.read_text()

    def write(self, path: str, content: str, overwrite: bool = False) -> str:
        """Create a memory file.

        Args:
            path: File path inside the memory folder.
            content: The full content of the file.
            overwrite: Set to true only to replace a file that already exists.
        """
        full = self._path(path)
        with self._lock:
            if full.exists() and not overwrite:
                raise ToolException(f"{path} already exists. Read it and use edit.")
            full.parent.mkdir(parents=True, exist_ok=True)
            full.write_text(content)
        return f"Wrote {path}."

    def edit(self, path: str, old: str, new: str) -> str:
        """Replace one exact piece of text in a memory file.

        Args:
            path: File path inside the memory folder.
            old: The exact text to replace. It must appear once in the file.
            new: The text to put in its place.
        """
        with self._lock:
            text = self.read(path)
            if text.count(old) != 1:
                raise ToolException(f"The text must appear exactly once in {path}.")
            self._path(path).write_text(text.replace(old, new))
        return f"Edited {path}."

    def glob(self, pattern: str = "**/*") -> str:
        """List memory files that match a glob pattern.

        Args:
            pattern: Glob pattern, e.g. "**/*.md". Defaults to every file.
        """
        files = sorted(p.relative_to(self.root).as_posix()
                       for p in self.root.glob(pattern) if p.is_file())
        return "\n".join(files) or "No files."

    def grep(self, pattern: str) -> str:
        """Find lines in memory files that match a regular expression.

        Args:
            pattern: Regular expression, e.g. "TIDEWICK_[A-Z_]+".
        """
        hits = []
        for file in sorted(self.root.glob("**/*")):
            if not file.is_file():
                continue
            for n, line in enumerate(file.read_text().splitlines(), start=1):
                if re.search(pattern, line):
                    hits.append(f"{file.relative_to(self.root)}:{n}: {line}")
        return "\n".join(hits) or "No matches."

    def delete(self, path: str) -> str:
        """Delete a memory file, after its facts have been merged elsewhere.

        Args:
            path: File path inside the memory folder.
        """
        full = self._path(path)
        with self._lock:
            if not full.is_file():
                raise ToolException(f"No file at {path}.")
            full.unlink()
            # drop folders the delete left empty, so the layout stays clean
            parent = full.parent
            while parent != self.root and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
        return f"Deleted {path}."

    def tools(self, allow_delete: bool = False) -> list[BaseTool]:
        methods = [self.read, self.glob, self.grep]
        if not self.read_only:
            methods += [self.write, self.edit]
            if allow_delete:
                methods += [self.delete]
        tools = [tool(m, parse_docstring=True) for m in methods]
        for t in tools:
            t.handle_tool_error = True
        return tools