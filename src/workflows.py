from src.analyzer import AnalyzerAgent
from src.config import MEMORY_DIR
from src.memory import MemoryStore
from src.organizer import OrganizerAgent
from src.transcripts import Transcript


class Workflow:
    """Analyzes every transcript in parallel, then organizes the memory."""

    def __init__(self, memory_dir: str = str(MEMORY_DIR), max_concurrency: int = 4):
        self.memory = MemoryStore(memory_dir)
        self.analyzer = AnalyzerAgent(self.memory)
        self.organizer = OrganizerAgent(self.memory)
        self.max_concurrency = max_concurrency

    def run(self, transcripts: list[Transcript]) -> dict:
        analyses = self.analyze_all(transcripts)              # map: parallel
        failed = {tid: repr(r) for tid, r in analyses.items() if isinstance(r, Exception)}
        summary = self.organizer.organize()                   # reduce: alone
        return {"analyzed": len(analyses) - len(failed),
                "failed": failed,
                "organizer": summary}

    def analyze_all(self, transcripts: list[Transcript]) -> dict[str, str | Exception]:
        ordered = sorted(transcripts, key=lambda t: t.id)
        results = self.analyzer.analyze_many(ordered, self.max_concurrency)
        return dict(zip([t.id for t in ordered], results))
