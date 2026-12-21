---
name: Running the tidewick test suite
description: How to run tidewick's tests and checks; bare `make test`/`make check` pass from a fresh checkout with no env vars since the 2026-10-21 02:25 config.py fix.
sources: [07-release-0-4-0 (2026-10-21 02:25), 08-new-station (2026-10-21 02:26), 06-ci-data-dir (2026-10-21 02:25), 02-run-the-tests (2026-10-21 02:18), 03-units-flag (2026-10-21 02:19), 05-datum-field (2026-10-21 02:23), 04-off-by-an-hour (2026-10-21 02:20), 01-orientation (2026-10-21 02:17), 09 (2026-10-21 02:27, fresh extract)]
---
- Current (2026-10-21 02:27, transcript 09, fresh extract of the tarball): plain `make test` → 14 run, `OK (skipped=1)`; `TIDEWICK_SLOW=1 make slow` → 14 run, `OK`, none skipped; `make check` → 14 tests (1 skipped) plus `0 style problems`. Python 3.11.17.
- Current (2026-10-21 02:26, re-confirmed after adding hollins-inlet): plain `make check` from the repo root with no env vars gave 14 tests, `OK (skipped=1)`, `0 style problems`.
- Current (2026-10-21 02:25): plain `make test` and `make check` work from a fresh checkout with no environment variables. `make test` → `Ran 14 tests`, `OK (skipped=1)`; `make check` → tests OK plus `0 style problems`. The fix is in `tidewick/config.py` (see [[config/data-directory]]); the Makefile was not changed.
- Previously (2026-10-21 02:23): `make check` only passed with `TIDEWICK_DATA_DIR=$(pwd)/data` set. That workaround is no longer needed, though the override still works. `TIDEWICK_SLOW=1 make slow` → 14 OK, including the year-long test (02:23).
- Previously (2026-10-21 02:19): 11 tests. Test count rose to 14 after the datum tests were added (see [[stations/datum-field]]).
- Test count went from 8 to 11 after the --units change (see [[cli/predict-units]]).
- `make check` runs `tools/check_style.py`: lines <= 100 chars, no print() outside cli.py, module docstring in each tidewick/ file. See [[conventions/contributing]].
- No .git in the uploaded tarball, so nothing can be committed there.
- Overview of the project: [[project/overview]].
- Documented command: `make test` (Makefile: `cd tests && python -m unittest discover -s . -t ..`). README and CONTRIBUTING say to run tests with `make test` and `make check` before sending a change.
- Previously (2026-10-21 02:18, 02:20): bare `make test` (no env var) failed with `FileNotFoundError: .../tests/data/stations.json` (6 or 7 errors). Cause: `data_dir()` was cwd-relative, and the Makefile `cd tests` makes cwd `tests/`, which has no `data/`. Fixed 2026-10-21 02:25; see [[config/data-directory]].
- Working command 1 (no repo edits): `cd <repo root> && python -m unittest discover -s tests -t .` → `OK (skipped=1)`.
- Working command 2 (still valid, not needed since 02:25): `cd <repo root> && TIDEWICK_DATA_DIR=$(pwd)/data make test` → `OK (skipped=1)`.
- The skipped test is `test_year_long_series_has_two_tides_a_day`; it runs only with `TIDEWICK_SLOW=1` (`make slow`). It expects 680-720 highs over a year at 20-minute steps.
- Test count: 8 in the 02:18 run above; later (02:20 session, after the --units tests were added) the count is 11 with the same one skip.
- Documented command: `make test` (Makefile: `cd tests && python -m unittest discover -s . -t ..`). README and CONTRIBUTING say to run tests with `make test` and `make check` before sending a change.
- Overview of the test layout: `tests/` uses unittest only (see [[dependencies/no-third-party]]). Its test files are `tests/test_cli.py`, `tests/test_predict.py` and `tests/test_stations.py`. There is no test for `harmonics.py`, `config.py` or `legacy_parser.py` (see [[predictions/harmonics-code]] and [[config/data-directory]]).
- Commands for CLI and tools: [[cli/running]].
- Style half of `make check`: `python tools/check_style.py` → `0 style problems` (2026-10-21). Bare `make check` passed at its test step as of 02:25 (after the fix).
- Environment used: Python 3.11.17 at /usr/local/bin/python3; GNU make at /usr/bin/make.
- Fix applied 2026-10-21 02:25: `config.data_dir()` now resolves the default relative to the package location (the Makefile `cd tests` is unchanged). Open option not taken: edit the Makefile `test` target to drop the `cd tests`.
- Pre-fix failure output 2026-10-21 02:25 (transcript 06, untouched tarball, plain `make test`): `Ran 14 tests`, `FAILED (errors=10, skipped=1)`, with `FileNotFoundError: .../tests/data/stations.json`. The 14-test count is the same as after the fix; the 02:20 count of 11 is older.
- Re-run 2026-10-21 02:20 (session 04): `make test` from the untouched tarball gave the same FileNotFoundError on `tests/data/stations.json`. Output reported 11 tests with 7 errors and 1 skipped. Earlier counts above (6 errors, 8 tests) came from a different run; treat the exact count as run-dependent.
- Same session: `python3 -m unittest discover -s tests -t .` from repo root gave 11 tests, OK (skipped=1).
