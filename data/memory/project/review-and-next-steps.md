---
name: Project review and proposed next steps
description: 2026-10-21 whole-repo review of tidewick 0.4.0 - docs that no longer match code, CLI error-path gaps, test gaps, and a prioritized next-step list (nothing fixed yet).
sources: [10-todo-review (2026-10-21 02:28)]
---
# State reviewed (10-todo-review, 2026-10-21 02:28)
Repo at 0.4.0 (CHANGELOG 0.4.0 - 2026-10-21 lists `--units`, `datum`, and the config data-dir fix). `make check` run from root: 14 tests OK (1 skipped), `0 style problems`. No code changed in that session (review only; repacked untouched tree to `/mnt/session/outputs/tidewick.tar.gz`).

# Docs that no longer match the code
- README "Data directory" ("`./data` when not set") and `docs/ARCHITECTURE.md` `config.py` bullet ("./data relative to the working directory") are stale: `config.py` now uses `<repo root>/data` anchored to `__file__` (0.4.0 fix). See [[project/tidewick-overview]].
- `docs/ARCHITECTURE.md`/README don't mention `datum` or `--units`.
- Wording of legacy_parser rationale: reviewer thought it obsolete (no 0.x files in repo, no callers), but the maintainer decision says it stays until a downstream user's two 0.x files are converted, which can't be seen from the repo - see [[decisions/legacy-parser]].

# Verified gaps (code facts)
- CLI error paths print raw tracebacks, none tested: unknown station (`ValueError: no station 'x' in stations.json`), bad `--at` (`Invalid isoformat string`), `--hours 0` (`hours and step_minutes must be positive`). `cli.main` has no try/except.
- `config.data_dir()` has no tests (cwd independence, `TIDEWICK_DATA_DIR` override); there are no tests for `legacy_parser` or `harmonics` directly.
- `Station.utc_offset_hours` is loaded but never used (see [[decisions/time-handling]]). `data/stations.json` mixes int/float offsets (-8 vs -8.0), cosmetic.
- `tools/make_fixtures.py` does not write `datum`, has lines >100 chars (style check only covers `tidewick/`), and its docstring is a single long line.
- `predict` without `--at` uses `datetime.now()` (machine local time, not station standard time) for the series start - possible inconsistency with the standard-time policy (observed in cli.py line 44, not raised by the reviewer).

# Reviewer's prioritized next steps (proposal, not decided)
1. Graceful CLI errors (clean message + nonzero exit) with tests.
2. Update README/ARCHITECTURE for the real data-dir default.
3. Add tests for `config.data_dir()`.
4. Resolve `legacy_parser.py` (delete when downstream files converted; confirm with maintainers first).
5. Decide the purpose of `utc_offset_hours` (use or drop) - note dropping/using it touches the no-DST decision.
