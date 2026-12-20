---
name: Running the tidewick test suite
description: How to run tests/checks for tidewick; `make test` is broken as documented, the working commands, expected counts, and a peak-finding recipe.
sources: [02-run-the-tests, 03-units-flag, sesn_example01, sesn_example04, sesn_example05, sesn_example06, sesn_example08, sesn_example09, sesn_example10]
---
- Documented command: `make test` (Makefile: `cd tests && python -m unittest discover -s . -t ..`).
- **It fails** (6 errors, `FileNotFoundError: /work/tidewick/tests/data/stations.json`). Cause: `tidewick/config.py` `data_dir()` uses `TIDEWICK_DATA_DIR`, else `Path.cwd() / "data"`; the Makefile's `cd tests` makes cwd `tests/`, which has no `data/`. Not a test-logic bug.
- Working commands (no repo edits needed):
  - From repo root: `python -m unittest discover -s tests -t .` -> `Ran 8 tests, OK (skipped=1)`.
  - Keep make: `TIDEWICK_DATA_DIR=$(pwd)/data make test` -> OK (skipped=1).
  - `TIDEWICK_DATA_DIR=$(pwd)/data make check` from repo root works; also for `make slow`.
- Slow test (`test_year_long_series_has_two_tides_a_day`) is skipped unless `TIDEWICK_SLOW=1`. `make slow` sets `TIDEWICK_SLOW=1` (all tests run, none skipped) and has the same cwd problem; use the env var with the data dir too.
- Style check: `python tools/check_style.py` -> "0 style problems". `make check` = `make test` + `python tools/check_style.py` (lines <=100, no `print()` outside cli.py, module docstring in every `tidewick/` file); it inherits the test target breakage.
- Counts: baseline 8 tests (1 skipped); after `--units` work 11 tests (1 skipped), `0 style problems`; `make slow` -> 11 OK.
- Proper fix suggested earlier (not applied then): drop `cd tests` in the Makefile, or make `config.data_dir()` resolve relative to the package/repo root. Some sessions ask for the env-var workaround instead of editing code.
- **FIXED in sesn_example06** (user asked for a code fix that works with no env vars): `config.py` now uses `_REPO_ROOT = Path(__file__).resolve().parent.parent` and `data_dir()` returns `TIDEWICK_DATA_DIR` if set, else `_REPO_ROOT / "data"`. Makefile untouched. After fix: `make test` -> 14 tests OK (skipped=1) (10 errors before); `make check` -> OK + 0 style problems; default works from cwd `/`; override verified (`TIDEWICK_DATA_DIR=/tmp/nope` -> `/tmp/nope`). If working from a tarball that predates this fix, the env-var workaround above is still needed. Fixed repo was repacked to /mnt/session/outputs/tidewick.tar.gz.
- Re-confirmed in sesn_example04 (11 tests now; 7 errors under plain `make check`, also on the untouched tarball). `python3 -m unittest discover -s tests -t .` from root passes; check_style gives 0 problems.
- Re-confirmed in sesn_example05 (10 errors under plain `make test`; 14 tests after datum work, 1 skipped; `make slow` with env var -> 14 OK). Note `make` isn't told about the env var anywhere in README/CONTRIBUTING beyond the data-dir section.
- sesn_example09 (newer; tarball with 14 tests): plain `make test`, `make slow`, `make check` all PASSED from repo root with no `TIDEWICK_DATA_DIR` set: `Ran 14 tests OK (skipped=1)`; `make slow` -> `Ran 14 tests OK` (none skipped); style `0 style problems`. So the cwd failure above does not always reproduce; try plain `make` first and fall back to the env var if you see FileNotFoundError for `tests/data/stations.json`. Test count varies by tarball (8, 11, 14).
- sesn_example10: plain `make check` from repo root again passed (14 tests, 1 skipped, 0 style problems) on the 0.4.0 tarball; Python 3.11.17.
- CONFLICT: [sesn_example05] says plain `make test` gives 10 errors with 14 tests; [sesn_example08, sesn_example09, sesn_example10] say plain `make test`/`make check` passes with 14 tests and no env var (sesn_example06 fixed config.py; unclear which tarballs had the fix).
- Recipe for finding high tides: `predict.series(station, datetime(Y,M,D), hours=24, step_minutes=1)` (run with `TIDEWICK_DATA_DIR=$(pwd)/data`) and pick local maxima.
- Newer (sesn_example08): plain `make check` from repo root PASSED with no env var set: `Ran 14 tests, OK (skipped=1)`, `0 style problems`. So the cwd failure may be environment-dependent (or tests changed, now 14); if `make test` errors, fall back to the env-var/root commands above.
- Env: Python 3.11.17, make at /usr/bin/make. Repo tarball was at /mnt/session/uploads/repo/tidewick.tar.gz, extracted to /work/tidewick. See [[project/tidewick-overview]].
