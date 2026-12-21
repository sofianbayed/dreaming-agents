"""Paths and settings shared by every script. Swap DATASET_DIR to dream on other data."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATASET_DIR = ROOT / "data" / "tidewick-coding-agent"
TRANSCRIPTS_DIR = DATASET_DIR / "transcripts"
QUESTIONS_FILE = DATASET_DIR / "eval_questions.json"

MEMORY_DIR = ROOT / "memory"   # what the agents read and write
RUNS_DIR = ROOT / "runs"       # run state, lock and eval results

MODEL = "anthropic:claude-haiku-5-5"
