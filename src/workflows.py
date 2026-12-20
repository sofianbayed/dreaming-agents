# src/workflows.py
from src.analyzer import AnalyzerAgent
from src.lead import LeadAgent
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


class AgenticWorkflow:
    """Drop-in alternative to Workflow: same run(transcripts) -> dict, but a model plans."""

    def __init__(self, memory_dir: str = "data/memory",
                 model: str = "anthropic:claude-sonnet-5-5"):
        self.memory = MemoryStore(memory_dir)
        self.analyzer = AnalyzerAgent(self.memory)
        self.organizer = OrganizerAgent(self.memory)
        self.model = model

    def run(self, transcripts: list[Transcript]) -> dict:
        lead = LeadAgent(transcripts, self.analyzer, self.organizer, self.model)
        report = lead.lead()

        organizer_forced = lead.organizer_report is None and bool(lead.analyzed)
        if organizer_forced:
            lead.organizer_report = self.organizer.organize()

        return {"analyzed": len(lead.analyzed),
                "failed": lead.not_analyzed(),
                "organizer": lead.organizer_report,
                "organizer_forced": organizer_forced,
                "plan": lead.calls,
                "lead": report}
