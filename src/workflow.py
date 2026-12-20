# src/workflow.py
from src.analyzer import AnalyzerAgent
from src.organizer import OrganizerAgent
from src.memory import MemoryStore
from src.transcripts import Transcript


class Workflow:
    """Analyzes every transcript in parallel, then organizes the memory."""

    def __init__(self, memory_dir: str = "data/memory", max_concurrency: int = 4):
        self.memory = MemoryStore(memory_dir)
        self.analyzer = AnalyzerAgent(self.memory)
        self.organizer = OrganizerAgent(self.memory)
        self.max_concurrency = max_concurrency

    def run(self, transcripts: list[Transcript]) -> dict:
        analyses = self.analyze_all(transcripts)              # map: parallel
        failed = [tid for tid, r in analyses.items() if isinstance(r, Exception)]
        summary = self.organizer.organize()                   # reduce: alone
        return {"analyzed": len(analyses) - len(failed),
                "failed": failed,
                "organizer": summary}

    def analyze_all(self, transcripts: list[Transcript]) -> dict[str, str | Exception]:
        ordered = sorted(transcripts, key=lambda t: t.id)
        results = self.analyzer.analyze_many(ordered, self.max_concurrency)
        return dict(zip([t.id for t in ordered], results))