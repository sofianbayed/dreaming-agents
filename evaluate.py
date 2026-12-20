import json
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv

from src.consumer import ConsumerAgent
from src.judge import Judge

load_dotenv()

SETUPS = {
    "no_memory": None,
    "raw_transcripts": "data/cookbook/transcripts",
    "dreamed": "data/memory",
}
questions = json.loads(Path("data/cookbook/eval_questions.json").read_text())
judge = Judge()
rows = []

for setup, folder in SETUPS.items():
    answers = ConsumerAgent(folder).ask_many([q["question"] for q in questions])
    for q, a in zip(questions, answers):
        row = {"setup": setup, "id": q["id"], "trap": q["trap"]}
        if isinstance(a, Exception):
            rows.append({**row, "label": "error", "answer": repr(a), "tokens": 0})
            continue
        verdict = judge.grade(q, a["answer"])
        rows.append({**row, **a, "label": verdict.label, "reasoning": verdict.reasoning})

out = Path("data/eval/results.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(rows, indent=2))

for setup in SETUPS:
    mine = [r for r in rows if r["setup"] == setup]
    n = Counter(r["label"] for r in mine)
    tokens = sum(r["tokens"] for r in mine)
    print(f"{setup:16} correct {n['correct']}/{len(mine)}  stale {n['stale']}  "
          f"wrong {n['wrong']}  dont_know {n['dont_know']}  tokens {tokens:,}")