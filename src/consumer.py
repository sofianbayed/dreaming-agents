from langchain.agents import create_agent
from langchain.agents.middleware import ToolCallLimitMiddleware
from langchain_core.tools import ToolException

from src.config import MEMORY_DIR, MODEL
from src.memory import MemoryStore
from src.prompts import CONSUMER_PROMPT, NO_MEMORY_PROMPT

INDEX_LIMIT = 4096
# same reading budget for every setup: a real assistant can't reread all history per question
MAX_TOOL_CALLS = 4


class ConsumerAgent:
    """A fresh session that answers questions from memory, without changing it."""

    def __init__(self, memory_dir: str | None = str(MEMORY_DIR),
                 model: str = MODEL):
        if memory_dir is None:
            tools, prompt = [], NO_MEMORY_PROMPT
        else:
            memory = MemoryStore(memory_dir, read_only=True)
            tools = memory.tools()
            prompt = CONSUMER_PROMPT.format(index=self._index(memory))
        self.agent = create_agent(
            model, tools=tools, system_prompt=prompt,
            middleware=[ToolCallLimitMiddleware(run_limit=MAX_TOOL_CALLS, exit_behavior="continue")],
        )

    @staticmethod
    def _index(memory: MemoryStore) -> str:
        try:
            index = memory.read("_index.md")
        except (ToolException, FileNotFoundError):
            return "There is no index. Use glob to list the files."
        if len(index) > INDEX_LIMIT:
            index = index[:INDEX_LIMIT] + "\n[index cut off: use glob to see every file]"
        return index

    def ask(self, question: str) -> dict | Exception:
        result = self.agent.invoke({"messages": [{"role": "user", "content": question}]})
        return self._summary(result)

    def ask_many(self, questions: list[str], max_concurrency: int = 4) -> list[dict | Exception]:
        results = self.agent.batch(
            [{"messages": [{"role": "user", "content": q}]} for q in questions],
            config={"max_concurrency": max_concurrency},
            return_exceptions=True,
        )
        return [r if isinstance(r, Exception) else self._summary(r) for r in results]

    @staticmethod
    def _summary(result: dict) -> dict:
        ai = [m for m in result["messages"] if m.type == "ai"]
        return {
            "answer": result["messages"][-1].text,
            "tokens": sum((m.usage_metadata or {}).get("total_tokens", 0) for m in ai),
            "tool_calls": sum(len(m.tool_calls) for m in ai),
        }