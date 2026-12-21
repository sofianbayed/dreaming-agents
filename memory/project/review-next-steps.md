---
name: Proposed next steps from the 2026-10-21 review
description: Prioritized proposals from a whole-repo review on 2026-10-21 (error handling, data-dir docs and tests, legacy parser status, unused utc_offset_hours). Proposals only; none is implemented yet.
sources: [10-todo-review (2026-10-21 02:28)]
---
Review of tidewick 0.4.0 on 2026-10-21 (transcript 10). `make check` passed: 14 tests, 1 skipped, 0 style problems. Proposals, in priority order:

1. Make CLI errors clean instead of tracebacks: bad station id, malformed `--at`, non-positive `--hours`/`--step-minutes`. Untested today. See [[cli/error-handling]].
2. Correct the data-dir text in README.md and docs/ARCHITECTURE.md to match `config.py`. See [[config/data-directory]].
3. Add tests for `config.data_dir()` (cwd independence, `TIDEWICK_DATA_DIR` override). The 0.4.0 fix has no test. See [[config/data-directory]].
4. Decide the status of `legacy_parser.py`: delete it, or keep it with a test and accurate docs. See [[formats/legacy-0x-format]].
5. Decide what `Station.utc_offset_hours` is for. It is loaded and validated but never used by `predict.py` or `cli.py`. Either use it or drop it from the schema. See [[time/standard-time-no-dst]].

Docs that no longer match the code (as of 2026-10-21 02:28):
- README "Data directory" and ARCHITECTURE line 13 say the default is cwd-relative `./data`. The code uses the repo's `data/` (see item 2).
- [[project/overview]] gave the version as 0.3.1 before the 0.4.0 entry (since corrected there).
