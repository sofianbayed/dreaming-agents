---
name: Station datum field
description: How the optional per-station `datum` was added (data, Station, CLI output, tests) and what was left alone.
sources: [05-datum-field]
---
- Feature: optional `datum` string per station in `data/stations.json` (e.g. "MLLW"); default `"MSL"` when absent.
- Implementation:
  - `stations.py`: `Station` dataclass gained `datum: str` (placed before `constituents`); `load()` uses `entry.get("datum", "MSL")`. It is read from the **index entry** (stations.json), not the constituents file.
  - `cli.py`: `predict --at` prints `Port Avery (MLLW)  2026-03-01T06:00  2.86 m` (datum in parens after the name). Series output (no `--at`) is unchanged.
  - Data: port-avery = `"MLLW"`; cape-mallow left without the field to exercise the default (prints `(MSL)`).
  - Tests added: `test_datum_from_file`, `test_datum_defaults_to_msl` (test_stations.py); `test_predict_at_shows_datum` (test_cli.py). Total 14 tests (1 skipped without TIDEWICK_SLOW).
- Constraint: `test_predict_at_units_feet` parses the last two whitespace tokens (`split()[-2]`, `[-1]`) of the `--at` line, so keep height and units at the end of the line.
- Not changed: `legacy_parser.py` (frozen; it only builds constituents docs, not the index), `tools/make_fixtures.py` (new stations just fall back to MSL; it doesn't write `datum`), config.py/Makefile (forbidden by task).
- Resolves the open question in [[decisions/open-questions]] (datum in output: yes, for `predict --at`).
- Test commands: see [[build/tests]].
