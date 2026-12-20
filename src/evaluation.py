"""The fixed-question eval, reusable from evaluate.py and from dream.py's gate."""
import json
from collections import Counter
from pathlib import Path

from src.consumer import ConsumerAgent
from src.judge import Judge

QUESTIONS_FILE = Path(__file__).resolve().parent.parent / "data" / "cookbook" / "eval_questions.json"


def load_questions(path: Path = QUESTIONS_FILE) -> list[dict]:
    return json.loads(Path(path).read_text())


def run_eval(setup: str, folder: str | None, questions: list[dict],
             judge: Judge | None = None) -> list[dict]:
    """Ask every question with memory from `folder` (None = no memory) and grade each answer."""
    judge = judge or Judge()
    answers = ConsumerAgent(folder).ask_many([q["question"] for q in questions])
    rows = []
    for q, a in zip(questions, answers):
        row = {"setup": setup, "id": q["id"], "trap": q["trap"]}
        if isinstance(a, Exception):
            rows.append({**row, "label": "error", "answer": repr(a), "tokens": 0})
            continue
        verdict = judge.grade(q, a["answer"])
        rows.append({**row, **a, "label": verdict.label, "reasoning": verdict.reasoning})
    return rows


def summarize(rows: list[dict]) -> dict:
    n = Counter(r["label"] for r in rows)
    return {
        "correct": n["correct"], "stale": n["stale"], "wrong": n["wrong"],
        "dont_know": n["dont_know"], "error": n["error"], "total": len(rows),
        "tokens": sum(r["tokens"] for r in rows),
        "missed": sorted(r["id"] for r in rows if r["label"] != "correct"),
    }


def format_summary(s: dict) -> str:
    return (f"correct {s['correct']}/{s['total']}  stale {s['stale']}  wrong {s['wrong']}  "
            f"dont_know {s['dont_know']}  tokens {s['tokens']:,}")
