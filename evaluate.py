"""Ask the fixed questions with no memory, with the raw transcripts, and with the
dreamed memory, and grade every answer. Run dream.py first to build the memory."""
import argparse
import json

from dotenv import load_dotenv

from src.config import MEMORY_DIR, ROOT, RUNS_DIR, TRANSCRIPTS_DIR
from src.evaluation import format_summary, load_questions, run_eval, summarize
from src.judge import Judge

SETUPS = {
    "no_memory": None,
    "raw_transcripts": str(TRANSCRIPTS_DIR),
    "dreamed": str(MEMORY_DIR),
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--setups", nargs="+", choices=list(SETUPS), default=list(SETUPS))
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")

    questions = load_questions()
    judge = Judge()
    rows = []
    for setup in args.setups:
        rows += run_eval(setup, SETUPS[setup], questions, judge)

    out = RUNS_DIR / "eval" / "results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rows, indent=2))

    for setup in args.setups:
        score = summarize([r for r in rows if r["setup"] == setup])
        print(f"{setup:16} {format_summary(score)}  missed {score['missed']}")
    print(f"results: {out}")


if __name__ == "__main__":
    main()
