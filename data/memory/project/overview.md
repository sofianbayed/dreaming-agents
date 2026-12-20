---
name: tidewick overview and layout
description: What the tidewick repo is, its module layout, data format, CLI usage and config (version 0.4.0 as of 2026-10-21; 0.3.1 was the previous release).
sources: [10-todo-review (2026-10-21 02:28), 08-new-station (2026-10-21 02:26), 01-orientation (2026-10-21 02:17), 03-units-flag (2026-10-21 02:19), 05-datum-field (2026-10-21 02:23), 06-ci-data-dir (2026-10-21 02:25), 07-release-0-4-0 (2026-10-21 02:25), 09-refactor-harmonics (2026-10-21 02:27)]
---
# tidewick (v0.4.0)
Version bumped to 0.4.0 on 2026-10-21 (07-release-0-4-0); CHANGELOG now documents `--units`, `datum` and the data-dir fix. See [[release/process]]. Earlier "README/CHANGELOG not updated" notes below are superseded for CHANGELOG (README still has no `--units`/datum mention).

Fictional example project: dependency-free Python 3.11+ library and CLI. It predicts tide heights from harmonic constituents stored as JSON. The stations and numbers are made up.

## Layout
- `tidewick/`: `config.py` (data dir), `stations.py` (load and validate), `harmonics.py` (SPEEDS: M2, S2, N2, K1, O1, M4), `predict.py` (`height_at`, `series`, and `to_units(meters, units)` with `FEET_PER_METER = 3.28084`, added 2026-10-21), `cli.py` (argparse, the only module allowed to `print`), `legacy_parser.py` (frozen).
- `data/stations.json` is the index. `data/constituents/<id>.json` holds one file per station. Current stations: `port-avery`, `cape-mallow`, `hollins-inlet` (added 2026-10-21 via make_fixtures, 08-new-station; see [[build/add-station]]).
- `tests/`: unittest, with `test_cli`, `test_predict` and `test_stations`.
- `tools/check_style.py` and `tools/make_fixtures.py`. The second one writes a constituents file and updates `stations.json`. Its usage is `<id> <mean_level_m> <utc_offset_hours> "<Name>"`. It writes into `./data`, so it does change files.
- `docs/ARCHITECTURE.md` and `docs/adr/` (0001 stdlib only, 0002 JSON files rather than SQLite).

## Model
`h(t) = Z0 + sum A_i*cos(speed_i*t_hours + phase_i)`. The epoch is 2026-01-01T00:00 in local standard time. There is deliberately no DST handling anywhere; `utc_offset_hours` is loaded but unused. See [[decisions/time-handling]] (the `--at` help text and README now say "standard time", added 2026-10-21).

## Running
```
python -m tidewick stations
python -m tidewick predict port-avery --hours 24 [--step-minutes 60]
python -m tidewick predict cape-mallow --at 2026-03-01T06:00
python -m tidewick predict cape-mallow --at 2026-03-01T06:00 --units ft   # m (default) or ft
```
`--units` (argparse choices `m`/`ft`, default `m`) was added to `predict` on 2026-10-21 and changes the printed unit label too; `predict.height_at`/`series` still return metres. The change is uncommitted working-tree edits (the extracted repo had no `.git`) in cli.py, predict.py, tests/test_cli.py, tests/test_predict.py. README was not updated. Previously (2026-10-21, 03-units-flag): CHANGELOG was not updated either; 07-release-0-4-0 later added the changelog entry.
## Refactor (09-refactor-harmonics, 2026-10-21 02:27)
Behaviour-preserving readability refactor, uncommitted: `harmonics.speed()` now uses `if name not in SPEEDS: raise KeyError(...)` (same message) instead of try/except; `predict.py` gained `MINUTES_PER_HOUR = 60`, `SECONDS_PER_HOUR = 3600.0`, a private `_hours_since_epoch(when)` helper, and `series()` is a comprehension returning `list[tuple[datetime, float]]` (step count still `int(hours * 60 / step_minutes) + 1`). Public signatures unchanged; all tests and style check identical before/after (see [[build/tests]]). Callers: cli.py uses `predict.to_units/height_at/series`; stations.py uses `harmonics.speed` for name validation. Repacked to /mnt/session/outputs/tidewick.tar.gz.

## Datum field (added 2026-10-21, 05-datum-field)
Optional `"datum"` string per entry in `data/stations.json` (e.g. `"MLLW"`); `stations.load()` uses `entry.get("datum", "MSL")` and `Station` has a `datum: str` field (before `constituents`). `predict --at` prints `Port Avery (MLLW)  2026-03-01T06:00  2.86 m` (datum in parentheses after the name; the last two tokens, height and unit, must stay last because test_predict_at_units_feet parses `split()[-2]`). The series output (no `--at`) is unchanged. port-avery has `MLLW`; cape-mallow has none (defaults to MSL). Tests added: test_datum_from_file, test_datum_defaults_to_msl (test_stations), test_predict_at_shows_datum (test_cli); 14 tests total. `tools/make_fixtures.py` was not changed (new stations default to MSL); `legacy_parser.py` untouched (it only parses constituents). README not updated (CHANGELOG got a datum entry later in 07-release-0-4-0). Uncommitted, no .git.

## Review findings (10-todo-review, 2026-10-21 02:28)
Read-only review; tree green (`make check`: 14 tests OK, skipped=1, 0 style problems). Known gaps:
- Docs stale: README "Data directory" section and `docs/ARCHITECTURE.md` (config.py bullet) still say the default is `./data` relative to the cwd; code uses `data/` next to the package (0.4.0 fix). Also README has no `--units`/datum mention.
- CLI error paths are untested and print raw tracebacks (uncaught ValueError): unknown station (`no station 'x' in stations.json`), bad `--at` (`Invalid isoformat string`), `--hours 0`/`--step-minutes 0` (`hours and step_minutes must be positive`). Candidate fix: catch in `cli.main`, print message to stderr, return nonzero.
- `config.data_dir()` has no tests (cwd independence, env override); no test_harmonics either.
- `Station.utc_offset_hours` loaded but unused; `stations.json` mixes `-8` and `-8.0`. Maintainer decision needed (use or drop); see [[decisions/time-handling]].
- Proposed priority order in that session: CLI errors, doc fix, config tests, legacy_parser status, utc_offset decision. Proposals only, nothing implemented.

Data dir: env `TIDEWICK_DATA_DIR`, else `data/` at the repo root next to the package (`Path(__file__).resolve().parent.parent / "data"`, fixed 2026-10-21 in 06-ci-data-dir). Previously: `./data` relative to the cwd, which broke `make test`; see [[build/tests]]. Note `tools/make_fixtures.py` still writes into `./data`. Conventions are in [[project/conventions]].
