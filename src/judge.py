from typing import Literal

from langchain.chat_models import init_chat_model
from pydantic import BaseModel, Field

from src.config import MODEL
from src.prompts import JUDGE_PROMPT


class Verdict(BaseModel):
    """The grade for one answer."""
    reasoning: str = Field(description="One or two sentences comparing the answer to the reference.")
    label: Literal["correct", "stale", "wrong", "dont_know"]


class Judge:
    def __init__(self, model: str = MODEL):
        self.llm = init_chat_model(model).with_structured_output(Verdict, method="json_schema")

    def grade(self, item: dict, answer: str) -> Verdict:
        message = (
            f"<question>{item['question']}</question>\n"
            f"<reference>{item['answer']}</reference>\n"
            f"<stale>{item['stale'] or 'none'}</stale>\n"
            f"<answer>{answer}</answer>"
        )
        return self.llm.invoke([
            {"role": "system", "content": JUDGE_PROMPT},
            {"role": "user", "content": message},
        ])