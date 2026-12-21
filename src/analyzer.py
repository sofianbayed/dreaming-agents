from langchain.agents import create_agent

from src.config import MODEL
from src.memory import MemoryStore
from src.prompts import ANALYZER_PROMPT
from src.transcripts import Transcript


class AnalyzerAgent:
    """Reads one transcript and updates the memory folder."""

    def __init__(self, memory: MemoryStore, model: str = MODEL):
        self.agent = create_agent(
            model,
            tools=memory.tools(),
            system_prompt=ANALYZER_PROMPT
        )

    def analyze(self, transcript: Transcript) -> str:
        result = self.agent.invoke(self._input(transcript))
        return result["messages"][-1].text

    def analyze_many(self, transcripts: list[Transcript],
                     max_concurrency: int = 4) -> list[str | Exception]:
        results = self.agent.batch(
            [self._input(t) for t in transcripts],
            config={"max_concurrency": max_concurrency},
            return_exceptions=True,
        )
        return [r if isinstance(r, Exception) else r["messages"][-1].text
                for r in results]

    def _input(self, transcript: Transcript) -> dict:
        created = transcript.created_at.strftime("%Y-%m-%d %H:%M") if transcript.created_at else "undated"
        message = (
            f"Transcript {transcript.id}: {transcript.title}\n"
            f"Created: {created}\n"
            f"Cite it in sources exactly as: {transcript.id} ({created})\n\n"
            f"<transcript>\n{transcript.text}\n</transcript>"
        )
        return {"messages": [{"role": "user", "content": message}]}