---
name: tidewick station data directory
description: How tidewick finds its station data (TIDEWICK_DATA_DIR override, else the repo's data/ dir resolved from the package location, not the cwd). Fixed 2026-10-21.
sources: [07-release-0-4-0 (2026-10-21 02:25), 06-ci-data-dir (2026-10-21 02:25), 02-run-the-tests (2026-10-21 02:18), 10-todo-review (2026-10-21 02:28), 01-orientation (2026-10-21 02:17)]
---
- Station data lives in the top-level `data/` (`stations.json` plus `data/constituents/<station-id>.json`).
- `tidewick/config.py` `data_dir()` (current, 2026-10-21 02:25): uses `TIDEWICK_DATA_DIR` if set, else `_REPO_ROOT / "data"`, where `_REPO_ROOT = Path(__file__).resolve().parent.parent`. Independent of the process cwd.
- Caveat: the default assumes tidewick runs from the source checkout. If the package is installed elsewhere (e.g. site-packages) the default will not find `data/`; set `TIDEWICK_DATA_DIR` in that case.
- Previously (2026-10-21 02:18): default was `Path.cwd() / "data"`, so commands run with cwd = `tests/` (as the Makefile `test` target does) failed with FileNotFoundError. Fixed by the change above. See [[build/tests]].
- Note: `tests/` has no `data/` directory.
- Also stale (checked 2026-10-21 02:28, transcript 10): README.md "Data directory" section still says "`./data` when that is not set". This is in addition to the ARCHITECTURE.md line noted above.
- Config gap: no test covers `config.data_dir()` (cwd independence or the TIDEWICK_DATA_DIR override); `tests/` has no config test. Shipped as the 0.4.0 fix (prepared 2026-10-21 02:25); see [[release/0-4-0]].
- Stale doc: `docs/ARCHITECTURE.md` still says `./data` relative to the working directory (as of 02:26). A `docs:` fix is pending.
- Verified 2026-10-21 02:25 (transcript 06): with `TIDEWICK_DATA_DIR=/tmp/nope`, `data_dir()` returns `/tmp/nope`; run from cwd `/`, it returns `/work/tidewick/data`. The fixed tree passed `make check` with 0 style problems.
- Confirmed 2026-10-21 02:27 (transcript 09): bare `make test`, `make slow` and `make check` from the repo root all pass with no env var set.
