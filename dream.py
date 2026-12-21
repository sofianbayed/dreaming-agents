"""Run one dream over the sessions not processed yet. Safe to run from cron."""
import argparse
import sys

from dotenv import load_dotenv

from src.config import ROOT
from src.nightly import DreamFailed, NightlyDream


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-new", type=int, help="process at most N new sessions, oldest first")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--gate", action="store_true",
                        help="run the eval on the new memory and roll back if it scores worse than last time")
    parser.add_argument("--tolerance", type=int, default=0,
                        help="how many extra misses the gate accepts (the eval is a bit noisy)")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")  # cron has no shell env, so no ANTHROPIC_API_KEY unless we load it
    try:
        NightlyDream(gate=args.gate, tolerance=args.tolerance).run(args.max_new, args.dry_run)
    except DreamFailed as e:
        sys.exit(str(e))


if __name__ == "__main__":
    main()
