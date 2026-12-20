---
name: Running the tidewick test suite and checks
description: How to run tidewick tests/style checks, the cwd/data-dir bug behind `make test` failures (fixed in session 06), test-writing gotchas and style rules.
sources: [02-run-the-tests, 01-orientation, 06-ci-data-dir, 03-units-flag]
---
## Commands
- Documented command: `make test` (README). Makefile target: `cd tests && python -m unittest discover -s . -t ..`.
- `make check` = test + `python tools/check_style.py` (style check gives "0 style problems", exit 0).
- The skipped test is `test_year_long_series_has_two_tides_a_day`; enable with `TIDEWICK_SLOW=1` (`make slow`).
- Env: Python 3.11.17, stdlib only (no third-party deps by policy). Confirmed in 01-orientation: 8 tests, 1 skipped; style 0 problems.

## The cwd/data-dir bug (older trees) and its fix
- Before session 06, `make test` failed (6 errors, 8 tests, 1 skipped): `FileNotFoundError: /work/tidewick/tests/data/stations.json`.
- Root cause: `tidewick/config.py` `data_dir()` used `TIDEWICK_DATA_DIR` or else `Path.cwd() / "data"`. The Makefile `cd tests` makes cwd `tests/`, so `./data` didn't exist. Not a test-logic bug. `make slow` had the same bug.
- Old workarounds (no repo edits): from repo root `python -m unittest discover -s tests -t .` -> `Ran 8 tests, OK (skipped=1)`; or `TIDEWICK_DATA_DIR=$(pwd)/data make test` / `make check` / `make slow`.
- Re-confirmed on older trees: session 03 (bare `make test` gives 6 errors; env-var `make check` passes, also `make slow`); session 04 (bare `make check` fails with 7 errors, 11 tests; identical on untouched tarball; `python3 -m unittest discover -s tests -t .` gave 11 tests OK, 1 skipped, 0 style problems).
- **FIXED in session 06**: `config.py` now has `_REPO_ROOT = Path(__file__).resolve().parent.parent` and `data_dir()` returns `TIDEWICK_DATA_DIR` if set, else `_REPO_ROOT / "data"` (cwd-independent). Makefile left unchanged (`cd tests` kept; the earlier suggestion to drop `cd tests` was not chosen). Result: bare `make test` -> `Ran 14 tests, OK (skipped=1)`; `make check` passes with 0 style problems, with no env vars. Override verified (`TIDEWICK_DATA_DIR=/tmp/nope` -> `/tmp/nope`); from cwd `/` default resolves to `/work/tidewick/data`. `TIDEWICK_DATA_DIR` remains only as an override.
- Session 07 (newer) re-confirmed: bare `make test` / `make check` pass (14 tests, OK, skipped=1; 0 style problems). The failure applies to older trees only. Fix is released in 0.4.0.
- Replaced note: session 05 said README/CONTRIBUTING don't mention the env var but `make` needs it (`TIDEWICK_DATA_DIR=/work/tidewick/data make check` -> OK, skipped=1; `TIDEWICK_SLOW=1 make slow` -> 14 OK); superseded by the session 06 fix.

## Test counts over time
- Baseline 8 tests (1 skipped); after `--units` work (03) 11 tests, `make slow` runs all 11 OK; after datum work (05) 14 tests. See [[tidewick/datum-field]].

## Style rules (tools/check_style.py)
- Lines <= 100 chars, no `print()` outside `cli.py`, module docstring in each `tidewick/` file.

## Test-writing gotchas
- CLI tests capture stdout with `contextlib.redirect_stdout` + `io.StringIO`, calling `cli.main([...])`.
- CLI output is rounded to 2 decimals, so a test comparing parsed printed ft vs printed m * 3.28084 fails at `places=2` (5.21 vs 5.2165); use `places=1`, or better compare against unrounded `predict` values.
- The extracted tarball has no `.git`; find changed files with `find . -newer /mnt/session/uploads/repo/tidewick.tar.gz -type f`. Deliver by tarring to `/mnt/session/outputs/tidewick.tar.gz` (clean `__pycache__` first).

See [[tidewick/overview]].
