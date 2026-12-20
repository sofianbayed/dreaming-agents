---
name: Station datum field
description: How the optional per-station `datum` field was added (data, Station, predict --at output) and what was left untouched.
sources: [sesn_example05]
---
- `data/stations.json`: optional `"datum"` string per station (e.g. "MLLW"); absent means "MSL". port-avery has `"MLLW"`; cape-mallow deliberately has none (exercises the default).
- `tidewick/stations.py`: `Station` dataclass gained `datum: str` (placed before `constituents`); `load()` uses `entry.get("datum", "MSL")`. `list_ids()` unaffected.
- `cli.py` `predict --at` output is now `Port Avery (MLLW)  2026-03-01T06:00  2.86 m` / `Cape Mallow (MSL)  2026-03-01T06:00  1.59 m`. Datum goes after the station name so the last two tokens (height, unit) stay put — `test_predict_at_units_feet` parses `split()[-2]`. Series output (no `--at`) is unchanged.
- Tests added: `test_datum_from_file`, `test_datum_defaults_to_msl` (test_stations.py); `test_predict_at_shows_datum` (test_cli.py). Total 14 tests (1 skipped without TIDEWICK_SLOW); `0 style problems`.
- Not changed: `legacy_parser.py` (frozen, only parses constituents docs), `config.py`, Makefile, `tools/make_fixtures.py` (new stations just get the MSL default; it doesn't accept a datum arg), README/CHANGELOG/docs.
- Run checks with `TIDEWICK_DATA_DIR=$(pwd)/data make check` — see [[build/tests]]. Resolves the question in [[open-questions]]. Related: [[project/units-option]], [[project/tidewick-overview]].
