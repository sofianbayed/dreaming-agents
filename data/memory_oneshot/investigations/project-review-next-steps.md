---
name: Project review and proposed next steps (0.4.0)
description: Findings from a read-through of tidewick 0.4.0 - stale docs, untested/unfriendly code paths, and a prioritized backlog.
sources: [10-todo-review]
---
State at review: version 0.4.0, `make check` green (14 tests, 1 skipped, 0 style problems), Python 3.11.17, no code changed in the session.

## Docs that no longer match code
- `README.md` ("Data directory": "`./data` when not set") and `docs/ARCHITECTURE.md` config.py bullet ("./data relative to the working directory") are stale: `config.py` defaults to `data/` next to the package (0.4.0 fix). Still unfixed (also noted in [[release/process]]).
- Also: `docs/ARCHITECTURE.md` does not mention the `datum` field; README layout is otherwise accurate.
- Do NOT treat `legacy_parser.py` as already obsolete just because the repo has no 0.x files or callers: per [[decisions/legacy-format]] two 0.x files are held by a downstream user; delete only after they are converted. (The review session itself wrongly suggested deleting it now.)

## Observed gaps (verified by running the CLI)
- CLI error paths print raw Python tracebacks, uncaught `ValueError`s: unknown station (`stations.load`), bad `--at` (`datetime.fromisoformat`), `--hours 0` / `--step-minutes <=0` (`predict.series`). No tests cover them. `cli.main` has no try/except.
- `config.data_dir()` has no tests (cwd independence, `TIDEWICK_DATA_DIR` override) despite being the 0.4.0 bug fix.
- `Station.utc_offset_hours` is loaded from stations.json but never used by predict.py/cli.py (all times are local standard time by design, see [[decisions/project-constraints]]).
- `data/stations.json` now lists three stations (port-avery with `datum: MLLW`, cape-mallow, hollins-inlet); utc_offset mixes int/float (`-8`, `-8.0`) - cosmetic. hollins-inlet has no test.
- `tools/make_fixtures.py` writes stations without `datum` and has a >100-char docstring line (check_style only scans `tidewick/*.py`, so not flagged). `datum` is shown only for `predict --at`, not series output (see [[decisions/open-questions]]).
- `legacy_parser.py` has no tests and no callers.

## Proposed priority list (as delivered to the user)
1. Graceful CLI errors (clean message + nonzero exit) with tests.
2. Fix README/ARCHITECTURE data-dir wording.
3. Add tests for `config.data_dir()`.
4. Resolve `legacy_parser.py` status (see caveat above; at minimum test it / correct rationale).
5. Decide the purpose of `utc_offset_hours` (use or drop).
