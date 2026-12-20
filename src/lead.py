import threading

from langchain.agents import create_agent
from langchain.agents.middleware import ToolCallLimitMiddleware
from langchain_core.tools import BaseTool, ToolException, tool

from src.analyzer import AnalyzerAgent
from src.organizer import OrganizerAgent
from src.prompts import LEAD_PROMPT
from src.transcripts import Transcript

SUMMARY_LIMIT = 1500


class LeadAgent:
    """Plans one dream run and delegates it. Never reads transcripts itself.
    Holds the run's sessions, their status, the tools and the agent: build one per run."""

    def __init__(self, transcripts: list[Transcript], analyzer: AnalyzerAgent,
                 organizer: OrganizerAgent, model: str = "anthropic:claude-sonnet-5-5"):
        self.transcripts = {t.id: t for t in transcripts}
        self.analyzer = analyzer
        self.organizer = organizer
        # recorded by code, not by the model
        self.analyzed: set[str] = set()
        self.failed: dict[str, str] = {}
        self.organizer_report: str | None = None
        self.calls: list[str] = []
        self._lock = threading.Lock()  # parallel tool calls run in threads
        # one call per session, one retry each, plus list_sessions, organize and slack
        self.max_tool_calls = 2 * len(transcripts) + 5
        self.agent = create_agent(
            model,
            tools=self.tools(),
            system_prompt=LEAD_PROMPT,
            middleware=[ToolCallLimitMiddleware(run_limit=self.max_tool_calls,
                                                exit_behavior="end")],
        )

    def lead(self) -> str:
        message = f"{len(self.transcripts)} new session(s) are ready. Run the dream."
        result = self.agent.invoke(
            {"messages": [{"role": "user", "content": message}]},
            config={"recursion_limit": 2 * self.max_tool_calls + 10},
        )
        return result["messages"][-1].text

    # --- status, for code ---

    def pending(self) -> list[str]:
        """Sessions not tried yet."""
        return [s for s in self.transcripts
                if s not in self.analyzed and s not in self.failed]

    def not_analyzed(self) -> list[str]:
        """Failed or skipped sessions, to retry next run."""
        return [s for s in self.transcripts if s not in self.analyzed]

    # --- tools, for the lead ---

    def list_sessions(self) -> str:
        """List the sessions to dream about, oldest first: id, date, title and size.
        Transcript text is not shown; analyzers read it."""
        lines = []
        for t in self.transcripts.values():
            date = t.created_at.strftime("%Y-%m-%d %H:%M") if t.created_at else "undated"
            status = " (done)" if t.id in self.analyzed else ""
            lines.append(f"{t.id} | {date} | {t.title} | {t.n_chars:,} chars{status}")
        return "\n".join(lines) or "No sessions."

    def analyze_transcript(self, session_id: str) -> str:
        """Run an analyzer on one session. It reads the transcript and updates
        memory itself. Returns its short report. Call several in one turn to
        run them in parallel.

        Args:
            session_id: An id from list_sessions.
        """
        t = self.transcripts.get(session_id)
        if t is None:
            raise ToolException(f"Unknown session {session_id}.")
        with self._lock:
            if session_id in self.analyzed:
                return f"{session_id} was already analyzed."
            self.calls.append(f"analyze {session_id}")
        try:
            report = self.analyzer.analyze(t)
        except Exception as e:
            with self._lock:
                self.failed[session_id] = repr(e)
            raise ToolException(f"Analyzer failed on {session_id}: {e}")
        with self._lock:
            self.analyzed.add(session_id)
            self.failed.pop(session_id, None)
        return report[:SUMMARY_LIMIT]

    def organize_memory(self) -> str:
        """Run the organizer once, after all analyzers have finished. It merges
        duplicates, fixes links and rebuilds _index.md. Returns its report."""
        if pending := self.pending():
            raise ToolException(f"Not yet analyzed: {', '.join(pending)}. "
                                "Analyze them (or let them fail) before organizing.")
        if self.organizer_report is not None:
            return "The organizer already ran."
        self.calls.append("organize")
        self.organizer_report = self.organizer.organize()
        return self.organizer_report[:SUMMARY_LIMIT]

    def tools(self) -> list[BaseTool]:
        tools = [tool(m, parse_docstring=True) for m in
                 (self.list_sessions, self.analyze_transcript, self.organize_memory)]
        for t in tools:
            t.handle_tool_error = True
        return tools

