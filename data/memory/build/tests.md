---
name: Running the tidewick test suite
description: `make test`/`make slow`/`make check` pass unmodified in checkouts that have the config.py fix (06-ci-data-dir, 2026-10-21 02:25; latest 14 tests, 1 skipped by default); earlier checkouts and the pristine tarball fail on cwd=tests/ data dir unless TIDEWICK_DATA_DIR is set or tests are run from the repo root.
sources: [01-orientation (2026-10-21 02:17), 02-run-the-tests (2026-10-21 02:18), 03-units-flag (2026-10-21 02:19), 04-off-by-an-hour (2026-10-21 02:20), 05-datum-field (2026-10-21 02:23), 06-ci-data-dir (2026-10-21 02:25), 07-release-0-4-0 (2026-10-21 02:25), 08-new-station (2026-10-21 02:26), 09-refactor-harmonics (2026-10-21 02:27), 10-todo-review (2026-10-21 02:28)]
---
# Running tests (tidewick, Python 3.11.17, stdlib unittest only)

## Current status (newest first)
- **10-todo-review (02:28):** 0.4.0 checkout, `make check` from root passed (14 tests, 1 skipped, 0 style problems); its `config.py` is already `__file__`-anchored, which explains why cwd=tests/ now works. No tests cover `config`.
- **09-refactor-harmonics (02:27):** `make test`, `make slow` and `make check` ALL PASSED with no env var and no cwd workaround: `make test` → `Ran 14 tests OK (skipped=1)`; `make slow` (TIDEWICK_SLOW=1) → 14 tests OK, none skipped (~0.07s); `make check` → tests + `0 style problems`. Identical before and after the harmonics/predict refactor. The cwd failure was not reproduced there (likely explanation: the 06-ci-data-dir config.py fix was present; unverified). No test for `harmonics` directly (covered via predict/stations tests).
- **08-new-station (02:26):** `make check` from repo root with NO env var passed: 14 tests OK (skipped=1), `0 style problems` (after adding station hollins-inlet data). So the cwd failure does not reproduce in every checkout state.
- **07-release-0-4-0 (02:25):** plain `make check` (no env var) passed before and after the version bump: 14 tests OK (skipped=1), `0 style problems`; `python -m tidewick --version` → `0.4.0`. Confirms the config.py fix was already in that working tree.
- **FIXED in 06-ci-data-dir (02:25):** `tidewick/config.py` now defaults to `_REPO_ROOT / "data"` with `_REPO_ROOT = Path(__file__).resolve().parent.parent`; `TIDEWICK_DATA_DIR` still overrides. After the fix, plain `make test` → `Ran 14 tests ... OK (skipped=1)`; `make check` → OK + `0 style problems`; `data_dir()` from cwd `/` → `/work/tidewick/data`; override gives the env path. The fix is only in that session's working copy / `/mnt/session/outputs/tidewick.tar.gz` (no commit); the pristine upload tarball still has the bug, so the workarounds below still apply to it. That checkout had 14 tests (10 errors before the fix, 1 skipped). Makefile unchanged.

## Previously (before the 06-ci-data-dir fix, 2026-10-21 02:17–02:23): `make test` failed
- **Root cause:** `tidewick/config.py` `data_dir()` returned `$TIDEWICK_DATA_DIR` or else `Path.cwd() / "data"`. The Makefile `cd tests` makes cwd `tests/`, so `tests/data` was looked for and didn't exist. Test logic is fine.
- 05-datum-field (02:23): `make test` failed without the env var (10 errors, `FileNotFoundError: /work/tidewick/tests/data/stations.json`). With `TIDEWICK_DATA_DIR=/work/tidewick/data make check`: 14 tests OK (skipped=1), style 0 problems; `... TIDEWICK_SLOW=1 make slow`: 14 OK, none skipped. Count went 11 → 14 after [[features/datum-field]]. README/CONTRIBUTING don't mention the env-var need for `make`, but it was required then.
- 04-off-by-an-hour (02:20): `make test` FAILED (same cwd cause); suite had 11 tests (1 skipped). `make check` showed 7 errors, reproduced on the pristine tarball. From root `python3 -m unittest discover -s tests -t . -v` → 11 OK (1 skipped); style 0 problems.
- 02-run-the-tests (02:18): 8 tests run, 6 errors, `FileNotFoundError: /work/tidewick/tests/data/stations.json`, 1 skipped; from root `Ran 8 tests ... OK (skipped=1)`. (Checkout state before the --units tests.)
- 03-units-flag (02:19): `TIDEWICK_DATA_DIR=$(pwd)/data make slow` passes (11 tests, none skipped, after the --units work); without the env var same cwd problem. `TIDEWICK_DATA_DIR=$(pwd)/data make check` passes (README/CONTRIBUTING-prescribed way; user said to set the env var rather than edit config.py/Makefile). Test count 8 → 11 after [[features/units-option]].
- Test count history: 8 → 11 → 14. The only skipped-by-default test is `test_year_long_series_has_two_tides_a_day`.

## Commands
- **Documented command:** `make test` (README: "Run them with `make test`"). Makefile target: `cd tests && python -m unittest discover -s . -t ..`
- Workarounds for checkouts without the fix (e.g. pristine tarball), no repo file changes:
  - From repo root: `python -m unittest discover -s tests -t .` → OK (skipped=1)
  - Keep the Makefile: `TIDEWICK_DATA_DIR=$(pwd)/data make test` → OK (skipped=1)
- `make slow` runs with `TIDEWICK_SLOW=1` (enables the year-long series test; skipped otherwise — expected).
- `make check` = `make test` + `python tools/check_style.py`. Style check alone: `0 style problems`, exit 0.
- **01-orientation (2026-10-21):** `tools/check_style.py` globs `tidewick/*.py` relative to cwd, so run it from the repo root. Default `python -m tidewick ...` CLI also needed cwd = repo root (or `TIDEWICK_DATA_DIR`) before the fix.

## Proper fixes
(a) make Makefile not `cd tests` — not done; (b) make `config.data_dir()` resolve relative to the package/repo root — applied in 06-ci-data-dir (2026-10-21 02:25) when the user explicitly asked for a code fix with no env vars. Earlier sessions (02–04) only suggested it because the user wanted the env-var workaround.

See [[project/tidewick-overview]].
