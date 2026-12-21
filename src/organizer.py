from langchain.agents import create_agent

from src.config import MODEL
from src.memory import MemoryStore
from src.prompts import ORGANIZER_PROMPT


class OrganizerAgent:
    """Cleans up the memory folder after all analyzers have run."""

    def __init__(self, memory: MemoryStore, model: str = MODEL):
        self.agent = create_agent(
            model,
            tools=memory.tools(allow_delete=True),
            system_prompt=ORGANIZER_PROMPT,
        )

    def organize(self) -> str:
        message = "All analyzers have finished. Organize the memory folder."
        result = self.agent.invoke({"messages": [{"role": "user", "content": message}]})
        return result["messages"][-1].text