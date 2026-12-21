---
name: Station datum field (shown in predict --at output)
description: Stations may carry an optional datum string (e.g. "MLLW") in stations.json, defaulting to "MSL"; it is printed in predict --at output since 2026-10-21 (user request). No formal decision recorded.
sources: [05-datum-field (2026-10-21 02:23), 00-maintainer-notes (undated)]
---
- `data/stations.json` entries take an optional `"datum"` string (example: `"MLLW"`). When absent, the loader uses `"MSL"` (`entry.get("datum", "MSL")` in `tidewick/stations.py`).
- The `Station` dataclass has a `datum: str` field.
- `python -m tidewick predict <id> --at <time>` prints the datum after the station name, e.g. `Port Avery (MLLW)  2026-03-01T06:00  2.86 m`. Height and units remain the last two whitespace-separated tokens; `test_predict_at_units_feet` depends on that.
- Implemented 2026-10-21 on a user request. Previously (undated maintainer notes): showing the datum in prediction output was an open question, with maintainers leaning yes. No formal decision is recorded.
- Only `--at` output shows the datum so far; the hourly series output does not.
- Current data (2026-10-21): `port-avery` has `"datum": "MLLW"`; `cape-mallow` omits it and so reports `MSL`.
- `tools/make_fixtures.py` does not write a datum; new stations get the `MSL` default.
- Tests: `tests/test_stations.py` (`test_datum_from_file`, `test_datum_defaults_to_msl`) and `tests/test_cli.py` (`test_predict_at_shows_datum`).
- Running the tests no longer needs `TIDEWICK_DATA_DIR` set (fixed 2026-10-21 02:25); see [[build/tests]].
- Related: [[time/standard-time-no-dst]].
