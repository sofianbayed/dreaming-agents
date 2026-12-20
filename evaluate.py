import json
from pathlib import Path

from dotenv import load_dotenv

from src.evaluation import format_summary, load_questions, run_eval, summarize
from src.judge import Judge

load_dotenv()

SETUPS = {
    "no_memory": None,
    "raw_transcripts": "data/cookbook/transcripts",
    "dreamed": "data/memory",
}
questions = load_questions()
judge = Judge()
rows = []

for setup, folder in SETUPS.items():
    rows += run_eval(setup, folder, questions, judge)

out = Path("data/eval/results.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(rows, indent=2))

for setup in SETUPS:
    print(f"{setup:16} {format_summary(summarize([r for r in rows if r['setup'] == setup]))}")
