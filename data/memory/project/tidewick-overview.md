---
name: tidewick project overview
description: Layout, conventions and constraints of the fictional tidewick tide-prediction repo.
sources: [07-release-0-4-0 (2026-10-21 02:25), 00-maintainer-notes (undated), 02-run-the-tests (2026-10-21 02:18), 03-units-flag (2026-10-21 02:19), 01-orientation (2026-10-21 02:17)]
---
# tidewick
Dependency-free Python (>=3.11) library/CLI predicting tides from JSON harmonic constituents (fictional stations). Repo tarball was at `/mnt/session/uploads/repo/tidewick.tar.gz`, extracted to `/work/tidewick`.

- Package `tidewick/`: `predict.py`, `stations.py`, `harmonics.py`, `cli.py`, `config.py`. `legacy_parser.py` is frozen (0.x format) — don't extend or depend on it.
- `data/`: `stations.json` + `constituents/<station-id>.json` (port-avery, cape-mallow; hollins-inlet added in 08-new-station session's working copy, see [[process/adding-a-station]]). Station ids lowercase kebab-case.
- Data dir: env `TIDEWICK_DATA_DIR`, else `<repo root>/data` anchored to `config.py`'s `__file__` (changed in 06-ci-data-dir, 2026-10-21 02:25). Previously: `./data` relative to **cwd**, which broke `make test` (cwd=tests/); the pristine tarball still has the cwd behaviour. See [[build/tests]].
- Tools: `tools/check_style.py` (lines ≤100 chars, no `print()` outside `cli.py`, module docstring in every `tidewick/` file), `tools/make_fixtures.py`.
- Conventions: stdlib only (also in tests); conventional commits (`feat(cli):`, `fix(predict):`); releases update CHANGELOG.md (newest first), `__version__`, tag `vX.Y.Z`. Latest release: 0.4.0 (2026-10-21), `__version__ = "0.4.0"`; previous 0.3.1 (2026-02-11). As of 10-todo-review (2026-10-21) README and ARCHITECTURE still describe the old cwd-relative data dir; see [[project/review-and-next-steps]].
- CLI: `python -m tidewick stations`, `predict <id> --hours N` / `--at ISO` / `--units m|ft` (see [[features/units-option]]).
- Stations in `stations.json` may carry an optional `datum` (default "MSL"); see [[features/datum-field]].
- Only `cli.py` may `print()`. One concern per change, with a test. No `.git` in the extracted tarball.

- Version at orientation (2026-10-21): `0.3.1`. Constituents known to `harmonics.py`: M2, S2, N2, K1, O1, M4. Model: h(t) = Z0 + sum A_i cos(speed_i * t_hours + phase_i), epoch 2026-01-01T00:00 local standard time.
- Run from repo root: `python -m tidewick predict port-avery --hours 24 [--step-minutes 60]`, `python -m tidewick predict cape-mallow --at 2026-03-01T06:00`.
- ADRs: 0001 stdlib only (2025-11) — CONFLICT: [01-orientation, 2026-10-21] says 2025-11; [00-maintainer-notes, undated] says decision 2026-01-14 (see [[decisions/no-dependencies]]); 0002 JSON files per station, not SQLite (2025-12; revisit if cross-station queries matter).
- Full contribution rules and how to add a station: [[project/conventions]].

How to run tests: [[build/tests]].
Decisions behind these conventions: [[decisions/no-dependencies]], [[decisions/python-version]], [[decisions/legacy-parser]] (to be deleted, not just frozen), [[decisions/time-handling]], [[decisions/station-ids]], [[process/releases]].
