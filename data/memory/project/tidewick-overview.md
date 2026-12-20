---
name: tidewick project overview
description: Layout, constraints, prediction model, design decisions, CLI details and tools of the fictional tidewick repo.
sources: [02-run-the-tests, 03-units-flag, sesn_example01, sesn_example04, sesn_example06, sesn_example08, sesn_example10]
---
- Dependency-free Python (>=3.11) library/CLI predicting tides from harmonic constituents in JSON. Stations: port-avery, cape-mallow.
- Layout: `tidewick/` (predict.py, stations.py, harmonics.py, cli.py, config.py), `data/` (stations.json, constituents/<id>.json), `tests/` (unittest), `tools/` (check_style.py, make_fixtures.py), `docs/` (ARCHITECTURE.md, adr/).
- Data dir: env `TIDEWICK_DATA_DIR`, else `<repo root>/data` anchored to `config.py`'s `__file__` (fixed in sesn_example06; previously `./data` relative to cwd, which broke `make test`). Older tarballs may still have the cwd-sensitive version; see [[build/tests]].
- CLI: `python -m tidewick stations`, `predict <id> --hours 24`, `predict <id> --at 2026-03-01T06:00`.
- Conventions: see [[conventions/contributing]].
- `tidewick/legacy_parser.py` is frozen (0.x text format); don't extend or depend on it.
- Latest changelog/version: 0.4.0 (2026-10-21); previous 0.3.1 (2026-02-11). See [[release/process]].
- Only `cli.py` prints. `predict.py` has `height_at`, `series`, `to_units`. Extracted repo had no `.git`; deliverable was a tarball in /mnt/session/outputs.

## Design details and tools
- Model: h(t) = mean_level + sum A_i*cos(speed_i*t_hours + phase_i); epoch 2026-01-01T00:00 local standard time; no DST handling anywhere, on purpose.
- Constituents known to harmonics.py: M2 S2 N2 K1 O1 M4 (unknown name -> KeyError listing known ones). stations.load raises ValueError for malformed id, unknown station, or constituents file whose `station` field mismatches.
- Both stations have `utc_offset_hours: -8`, which is unused by prediction code.
- CLI `predict`: `--hours` (default 24), `--step-minutes` (default 60), `--at YYYY-MM-DDTHH:MM`; without `--at` the series starts at the current hour (so output varies by run). `--version` is supported.
- `tools/make_fixtures.py <id> <mean_level_m> <utc_offset_hours> "<Name>"` writes a generated (random, seeded by id) constituents file and updates stations.json; run from repo root. `make fixtures` only prints --help.
- ADR 0001: stdlib only (runs anywhere with Python 3.11, no package index). ADR 0002: JSON files not SQLite (line-by-line review, add station = add file).

- Stations now: port-avery, cape-mallow, hollins-inlet (added via make_fixtures, see [[project/adding-a-station]]).

- Docs lag: README and ARCHITECTURE.md still describe the old cwd-relative `./data` default (as of sesn_example10); CLI has no friendly error handling. See [[project/review-and-next-steps]].

## Related
- Testing: [[build/tests]]. Feature history: [[project/units-option]]. Time policy: [[conventions/time-handling]].
