---
name: tidewick overview, architecture and CLI details
description: Layout, conventions, prediction formula, module responsibilities, data validation, CLI commands, `--units` feature and make_fixtures behaviour.
sources: [01-orientation, 02-run-the-tests, 03-units-flag]
---
## Project and layout
- Dependency-free Python (>=3.11) library/CLI predicting tide heights for fictional stations from JSON harmonic constituents. Repo delivered as `/mnt/session/uploads/repo/tidewick.tar.gz`; extracted to `/work/tidewick`; output tarball goes to `/mnt/session/outputs/`.
- Layout: `tidewick/` (predict.py, stations.py, harmonics.py, cli.py, config.py), `data/` (stations.json, constituents/<id>.json), `tests/`, `tools/` (check_style.py, make_fixtures.py), `docs/` (ARCHITECTURE.md, adr/).
- Data: `data/stations.json` plus `data/constituents/<id>.json`. Stations: port-avery and cape-mallow at 01-orientation; hollins-inlet added later (see [[tidewick/adding-a-station]]), so three now.
- Data dir: env `TIDEWICK_DATA_DIR` overrides; default is `<repo root>/data`, anchored to `config.py`'s `__file__` (changed in session 06; it used to be cwd-relative `./data`, which broke `make test`, see [[build/tests]]).
- ADRs: 0001 stdlib only/unittest; 0002 JSON files not SQLite (revisit if cross-station queries matter).

## Conventions
- CONTRIBUTING: stdlib only; conventional commits (`feat(cli):`, `fix(predict):`); style: lines <=100 chars, no `print()` outside cli.py, module docstring in every file under `tidewick/`; station ids lowercase kebab-case matching file names; releases update CHANGELOG (newest first), `__version__`, tag `vX.Y.Z`.
- `tidewick/legacy_parser.py` is frozen (0.x text format): don't extend or depend on it. See [[decisions/legacy-format]], [[decisions/project-constraints]], [[release/process]].
- Changelog version: 0.3.1 was latest at 02-run-the-tests; superseded by release 0.4.0 (see [[release/process]]).

## Architecture
- Formula: h(t) = Z0 + sum A_i*cos(speed_i*t_hours + phase_i). Epoch 2026-01-01T00:00 local standard time; deliberately no DST handling anywhere (ARCHITECTURE.md).
- Modules: `config.py` (data dir), `stations.py` (`STATION_ID` kebab-case regex, `list_ids`, `load`), `harmonics.py` (SPEEDS: M2,S2,N2,K1,O1,M4; unknown name -> KeyError listing known), `predict.py` (`height_at`, `series`; hours/step <= 0 -> ValueError), `cli.py` (argparse, only module allowed to print), `legacy_parser.py` (frozen).
- `stations.load` raises ValueError for malformed id, id missing in stations.json, or constituents file whose `station` field != id (fixed in 0.3.1).

## CLI (run from repo root)
- `python -m tidewick stations`; `predict <id> --hours N --step-minutes M`; `predict <id> --at 2026-03-01T06:00` (prints e.g. `Cape Mallow  2026-03-01T06:00  1.59 m`; later versions also show datum, see [[tidewick/datum-field]]). Series starts at the current local hour.
- `tools/make_fixtures.py <id> <mean_level_m> <utc_offset_hours> "<Name>"` writes a random (seeded by id) constituents file AND rewrites `data/stations.json` (relative to cwd). `make fixtures` only prints --help, harmless. Worked example: [[tidewick/adding-a-station]].
- **`--units` feature (session 03, left uncommitted then):** `predict --units {m,ft}` (argparse choices, default `m`). `predict.FEET_PER_METER = 3.28084` and `predict.to_units(meters, units)` (ValueError on unknown unit). Both the `--at` and series output paths in cli.py convert and print the unit label instead of hardcoded `m`. Tests: 2 in tests/test_predict.py, 1 in tests/test_cli.py. At session 03 README/CHANGELOG/version were not updated (the 0.4.0 release later added the changelog entry and version, see [[release/process]]). Sample: `predict cape-mallow --at 2026-03-01T06:00` -> `1.59 m` / `5.21 ft`; `--units km` -> argparse invalid choice error. Initially used 1/0.3048, switched to the 3.28084 constant as the user specified. See [[build/tests]].

See also [[tidewick/refactor-harmonics-predict]].
