---
name: tidewick contribution conventions
description: Rules from CONTRIBUTING.md, config env var, and tools for adding stations.
sources: [01-orientation (2026-10-21 02:17)]
---
# Conventions

- Python 3.11 floor; standard library only, including tests.
- Small changes, one concern each, with a test. Conventional commits: `feat(cli): ...`, `fix(predict): ...`, `docs: ...`.
- `make check` before sending a change. Style rules (tools/check_style.py): lines <= 100 chars, no `print()` in
  package outside `cli.py`, module docstring in every `tidewick/*.py`.
- Station ids: lowercase kebab-case; equal to file names under `data/constituents/`; the file's `station` field must match.
- Releases: update `CHANGELOG.md` (newest first, `## x.y.z - YYYY-MM-DD`), bump `__version__`, tag `vX.Y.Z`.
- `tidewick/legacy_parser.py` is frozen: don't extend or depend on it; to be deleted once 0.x data is converted.
- Config: `TIDEWICK_DATA_DIR` env var, else `data/` next to the package (repo root, `__file__`-anchored; was `./data` under cwd before 06-ci-data-dir, 2026-10-21 02:25).
- Add a station: `python tools/make_fixtures.py <id> <mean_level_m> <utc_offset_hours> "<Name>"` (run from repo root;
  writes constituents file with generated amplitudes and updates data/stations.json — it modifies files). Verified worked example: [[process/adding-a-station]].

Related: [[build/tests]], [[project/tidewick-overview]].
