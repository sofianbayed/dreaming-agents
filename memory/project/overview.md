---
name: tidewick project overview
description: What tidewick is (dependency-free Python tide predictor with a CLI), its layout, and where the station data comes from.
sources: [03-units-flag (2026-10-21 02:19), 08-new-station (2026-10-21 02:26), 10-todo-review (2026-10-21 02:28), 01-orientation (2026-10-21 02:17)]
---
- tidewick predicts tide heights for fictional stations from harmonic constituents in JSON. Example material only.
- Stdlib only, no third-party packages (ADR docs/adr/0001-stdlib-only.md). JSON files, not SQLite (ADR 0002).
- Layout: `tidewick/` package (`predict.py` arithmetic, `stations.py` loader, `harmonics.py` constituent speeds,
  `cli.py` command line, `config.py` data-dir lookup, `legacy_parser.py` frozen). `data/` holds `stations.json` and
  `constituents/<id>.json`. `tests/` uses unittest. `tools/` has `check_style.py` and `make_fixtures.py`.
- Stations: port-avery, cape-mallow, hollins-inlet (added 2026-10-21 02:26 with the fixture tool; Hollins Inlet has generated, not surveyed, constituents; see [[stations/adding-a-station]]). Previously (2026-10-21 02:19): only port-avery and cape-mallow. Local standard time (EPOCH 2026-01-01) at all stations. Heights in metres natively.
- Model: h(t) = mean_level_m + sum over constituents of A_i * cos(speed_i * t_hours + phase_i), where t_hours is hours since the 2026-01-01T00:00 epoch and speed_i (deg/hour) comes from `harmonics.SPEEDS`.
- Version 0.4.0 (`__version__` in tidewick/__init__.py; latest CHANGELOG entry 0.4.0 - 2026-10-21, which adds `--units`, the datum field and the cwd-independent data dir). Previously (2026-10-21 02:19): stated as 0.3.1, which was the latest release before 0.4.0.
- Commands: `python -m tidewick stations`, `python -m tidewick predict <id> --hours N` or `--at YYYY-MM-DDTHH:MM`,
  and `--units m|ft` (see [[cli/predict-units]]).
- Data dir: `TIDEWICK_DATA_DIR`, else `data/` at the repo root resolved from the package location (see [[config/data-directory]]; previously CWD-relative, changed 2026-10-21).
- Conventions: [[conventions/contributing]].
- Decision (ADR 0002, docs/adr/0002-json-files-not-sqlite.md, accepted 2025-12): station data stays as one JSON file per station under `data/constituents/`, listed in `data/stations.json`; SQLite was rejected. Why: files are reviewed line by line in pull requests; adding a station means adding a file; nothing needs cross-station queries. Revisit if cross-station queries become important.
- Other decisions: stdlib only ([[dependencies/no-third-party]]); no DST handling ([[time/standard-time-no-dst]]); Python 3.11 minimum ([[python/minimum-version]]).
