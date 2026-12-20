---
name: Station datum field
description: Optional per-station `datum` string (default "MSL") in stations.json, on Station, and shown in `predict --at` output; implemented 2026-10-21.
sources: [05-datum-field (2026-10-21 02:23)]
---
- `data/stations.json`: optional `"datum"` per station entry. port-avery = `"MLLW"`; cape-mallow deliberately has none (exercises default).
- `tidewick/stations.py`: `Station` dataclass gained `datum: str` (placed before `constituents`); `load()` uses `entry.get("datum", "MSL")`. `list_ids` unchanged.
- `tidewick/cli.py`: `predict --at` prints `Port Avery (MLLW)  2026-03-01T06:00  2.86 m` / `Cape Mallow (MSL)  ... 1.59 m` / `... 5.21 ft`. The datum goes after the name so the last two tokens (height, unit) stay put — `test_predict_at_units_feet` parses `split()[-2]`. The series (`--hours`) output is unchanged (no datum).
- Tests added: `test_datum_from_file`, `test_datum_defaults_to_msl` (tests/test_stations.py); `test_predict_at_shows_datum` (tests/test_cli.py). Suite is now 14 tests (1 skipped without TIDEWICK_SLOW).
- Not changed: `legacy_parser.py` (frozen; builds constituents docs, not the index), `tools/make_fixtures.py` (new stations just get the MSL default; it doesn't write datum), config.py, Makefile. CHANGELOG/README not updated.
- Resolves the open question in [[decisions/open-questions]] (datum in predictions). Verification: [[build/tests]]. See also [[features/units-option]].
