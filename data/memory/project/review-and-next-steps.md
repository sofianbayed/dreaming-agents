---
name: Project review and proposed next steps
description: Findings from a read-only review of tidewick (stale docs, untested/unfriendly spots) and the prioritized next-step list proposed to the user.
sources: [sesn_example10]
---
Review-only session: no code changed; untouched tree repacked to /mnt/session/outputs/tidewick.tar.gz. `make check` passed (14 tests, 1 skipped; `0 style problems`). Proposals only; nothing here was decided by the maintainer.

## Docs that no longer match the code (as of 0.4.0)
- README "Data directory" says `TIDEWICK_DATA_DIR`, "or `./data` when not set", and docs/ARCHITECTURE.md (`config.py` bullet) says "else ./data relative to the working directory". Real behaviour (`config.py`, 0.4.0 fix): `data/` next to the package, independent of cwd. Only the CHANGELOG was updated. Still to fix unless a later session did it.
- CONTRIBUTING/ARCHITECTURE say legacy_parser.py is kept until "the last 0.x data files are converted". The repo has no 0.x text files and nothing calls `parse_legacy` (no tests either). Note: the maintainer notes say two 0.x files are held by a downstream user, so deletion waits on them; see [[decisions/legacy-parser]].

## Observed weaknesses
- CLI error paths print raw tracebacks, no clean message and no tests: unknown station (`ValueError: no station 'nope-station' in stations.json`), `--at not-a-date` (`Invalid isoformat string`), `--hours 0` (`hours and step_minutes must be positive`). `cli.main` catches nothing.
- `config.data_dir()` has no tests (cwd independence, env override) even though it was the 0.4.0 bug fix. tests/ has only test_cli, test_predict, test_stations.
- `Station.utc_offset_hours` is loaded but unused by predict/cli (see [[conventions/time-handling]]). `stations.json` mixes `-8` and `-8.0` (cosmetic).
- `tools/make_fixtures.py` never writes `datum`, and its docstring line exceeds 100 chars (check_style only scans `tidewick/`, so it passes).

## Proposed priority list given to the user
1. Graceful CLI errors (plus tests).
2. Fix README/ARCHITECTURE data-dir text.
3. Add tests for `config.data_dir()`.
4. Resolve legacy_parser.py (delete or update rationale and test it).
5. Decide the purpose of `utc_offset_hours` (use it or drop it).

Related: [[project/tidewick-overview]], [[open-questions]].
