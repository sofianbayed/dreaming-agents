---
name: Release process
description: Releases are manual (changelog, bump __version__, tag vX.Y.Z); 0.4.0 was prepared 2026-10-21 (untagged, no git); no CI publishing exists and setting it up is unowned.
sources: [00-maintainer-notes (undated), 07-release-0-4-0 (2026-10-21 02:25)]
---
- 2026-03-03: Releases are cut by hand: 1) changelog entry, 2) bump `__version__`, 3) tag `vX.Y.Z`.
- No CI publish step yet; "set up publishing" is an open item with no owner.

## Release 0.4.0 (prepared 2026-10-21, 07-release-0-4-0)
- Changelog heading format: `## 0.4.0 - 2026-10-21`, newest first, above 0.3.1. Entries use conventional prefixes (`feat(cli):`, `feat(stations):`, `fix(config):`).
- 0.4.0 entries: `predict --units m|ft`; optional station `datum` in stations.json (default `MSL`, shown in `predict --at`); `fix(config)` data dir defaults to `data/` next to the package instead of the cwd.
- `__version__` in `tidewick/__init__.py` bumped 0.3.1 -> 0.4.0; `python -m tidewick --version` prints `0.4.0`.
- Tag the process calls for: `v0.4.0`. NOT created (no `.git` in the extracted tarball); run `git tag v0.4.0` after committing in a real checkout.
- Verified: `make check` from a fresh extract (no env vars) passes, 14 tests OK (skipped=1), `0 style problems`. Repacked to /mnt/session/outputs/tidewick.tar.gz.
- Without git history, "changes since 0.3.1" were derived by reading working-tree code/tests (file mtimes help: changed files are newer than 02:15) and the previous changelog.
- Follow-up left undone: `docs/ARCHITECTURE.md` still says config resolves `./data` relative to the working directory (stale after the config fix); README still doesn't mention the cwd fix. Suggest a `docs:` commit.
- Related: [[project/overview]], [[project/conventions]], [[build/tests]].
