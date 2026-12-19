import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class Transcript:
    id: str
    title: str
    created_at: datetime | None
    text: str
    source_path: Path

    @property
    def n_chars(self) -> int:
        return len(self.text)


class TranscriptLoader(ABC):
    patterns: tuple[str, ...] = ("*.txt", "*.md")

    def __init__(self, root: Path | str):
        self.root = Path(root)
        if not self.root.is_dir():
            raise FileNotFoundError(f"No transcript folder at {self.root}")

    def paths(self) -> list[Path]:
        found = {p for pattern in self.patterns for p in self.root.glob(pattern)}
        return sorted(found)

    def load(self) -> list[Transcript]:
        transcripts = [self.parse(p) for p in self.paths()]
        return sorted(transcripts, key=self._sort_key)

    @staticmethod
    def _sort_key(t: Transcript) -> tuple[datetime, str]:
        # Undated files sort first. The fallback must be timezone-aware too.
        return (t.created_at or datetime.min.replace(tzinfo=timezone.utc), t.id)

    @abstractmethod
    def parse(self, path: Path) -> Transcript: ...


class CookbookTranscriptLoader(TranscriptLoader):
    HEADER = re.compile(
        r"^SESSION (?P<session_id>\S+): (?P<title>.+?) "
        r"\(agent (?P<agent>[^;]+); created (?P<created>[^)]+)\)$"
    )

    def parse(self, path: Path) -> Transcript:
        text = path.read_text(encoding="utf-8")
        first_line = text.splitlines()[0] if text else ""
        if match := self.HEADER.match(first_line):
            title = match["title"]
            created_at = datetime.fromisoformat(match["created"])
        else:
            title = first_line.lstrip("# ").strip() or path.stem
            created_at = None
        return Transcript(id=path.stem, title=title, created_at=created_at,
                          text=text, source_path=path)