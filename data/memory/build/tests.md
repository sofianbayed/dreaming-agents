---
name: tidewick tests and make targets
description: How to run tidewick tests and checks; the cwd-caused `make test` FileNotFoundError is fixed in config.py as of 06-ci-data-dir, older workarounds kept for unfixed trees.
sources: [01-orientation (2026-10-21 02:17), 02-run-the-tests (2026-10-21 02:18), 03-units-flag (2026-10-21 02:19), 04-off-by-an-hour (2026-10-21 02:20), 05-datum-field (2026-10-21 02:23), 06-ci-data-dir (2026-10-21 02:25), 09-refactor-harmonics (2026-10-21 02:27)]
---
# Commands
- `make test` runs `cd tests && python -m unittest discover -s . -t ..`.
- `make slow` does the same with `TIDEWICK_SLOW=1`. That enables the year-long two-tides-a-day test, which is otherwise skipped.
- `make check` runs test and then `python tools/check_style.py`.
- `make fixtures` only prints the help for make_fixtures.

# FIXED in 06-ci-data-dir (2026-10-21 02:25)
`tidewick/config.py` now anchors the default data dir to the package: `_REPO_ROOT = Path(__file__).resolve().parent.parent`, default `_REPO_ROOT / "data"`. `TIDEWICK_DATA_DIR` still overrides (verified: prints `/tmp/nope`). From `/` the default resolves to `/work/tidewick/data`. After the fix, from a fresh extract with no env vars: `make test` runs 14 tests, OK (skipped=1); `make check` passes with `0 style problems`. Before the fix that tarball showed 14 tests, 10 errors, 1 skipped. The Makefile was left unchanged (still `cd tests`). Fixed tarball: /mnt/session/outputs/tidewick.tar.gz (not a commit). The workarounds below are only needed on a tree without this fix; the sections below are the earlier history.
Two-sentence cause: `data_dir()` defaulted to `cwd/data`, and the Makefile `cd`s into `tests/` first, so it looked in the nonexistent `tests/data`.

# Earlier known bug (observed 2026-10-21 before 06-ci-data-dir, Python 3.11.17)
`make test` as shipped FAILED. Latest observation (04-off-by-an-hour, 2026-10-21 02:20, repo already has the `--units` tests so 11 tests): 7 errors, 1 skipped, reproduced on a pristine tarball extract and also without the session's edits. Earlier (01-orientation, before `--units`) it was 8 tests with 6 errors and 1 skipped. Every test that needs station data raises `FileNotFoundError: /work/tidewick/tests/data/stations.json`. The Makefile `cd`s into `tests/`, and `config.data_dir()` defaults to `./data` relative to the cwd. `make check` therefore fails too, because it depends on test.
Nothing was fixed in the repo (re-confirmed in 02-run-the-tests, where the task was to get tests passing without editing any repo file). The workarounds below were verified again there.
Root-cause detail: `cd tests` changes the process cwd, so `Path.cwd() / "data"` becomes the nonexistent `tests/data`.
Proper fix options (the second was applied in 06-ci-data-dir): drop the `cd tests` in the Makefile `test` target, or make `config.data_dir()` resolve relative to the package/repo root.
`make slow` has the same cwd bug, but with `TIDEWICK_DATA_DIR=$(pwd)/data make slow` it passes (run 2026-10-21 in 03-units-flag; all 11 tests OK, including the year-long test).

Workarounds that work:
- Recommended: from the repo root, run `python -m unittest discover -s tests -t .` (add `-v` for detail). Result: 8 tests, OK (skipped=1).
- Run `TIDEWICK_DATA_DIR=$(pwd)/data make test`. Result: OK.
- A real fix would be to set the env var in the Makefile, or to make the tests set the data dir.

`python tools/check_style.py` run from the repo root prints "0 style problems". It globs the relative path `tidewick/*.py`, so it must also run from the root.

Confirmed again 2026-10-21 (03-units-flag): the recommended way when told not to edit config.py/Makefile is `TIDEWICK_DATA_DIR=$(pwd)/data make check` (and `make slow`) from the repo root. Both pass: 8 tests baseline, 11 after the `--units` change (1 skipped under `make check`; `make slow` runs all 11 OK), `0 style problems`.

Testing tip: CLI output is rounded to 2 decimals, so a test comparing printed ft against printed m * 3.28084 must use `places=1` (places=2 failed: 5.21 vs 5.2165).

Confirmed again 05-datum-field (2026-10-21 02:23): plain `make test` gave 14 tests, 10 errors (FileNotFoundError tests/data/stations.json). `TIDEWICK_DATA_DIR=/work/tidewick/data make check` → 14 tests OK (skipped=1), `0 style problems`; `TIDEWICK_DATA_DIR=... TIDEWICK_SLOW=1 make slow` → 14 OK. README/CONTRIBUTING do not mention the cwd problem explicitly.

Confirmed in 09-refactor-harmonics (2026-10-21 02:27), tree with the config fix: plain `make test` → 14 tests OK (skipped=1); `make slow` → 14 OK (0.07 s, none skipped); `make check` → `0 style problems`. Same results before and after a refactor of harmonics.py/predict.py. No env vars needed. There is no test_harmonics file; harmonics is only covered indirectly via test_predict/test_stations. To run "every test incl. skipped", run both `make test` and `make slow` (only one test is gated, by TIDEWICK_SLOW=1).

See [[project/overview]] and [[project/conventions]].
