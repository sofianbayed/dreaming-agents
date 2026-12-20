---
name: Release process
description: How tidewick releases are cut (manual) and the open publishing item.
sources: [00-maintainer-notes]
---
- Releases are manual (as of 2026-03-03): add changelog entry, bump `__version__`, tag `vX.Y.Z`.
- No CI publish step exists. "Set up publishing" is an open item with no owner.
- CONTRIBUTING format: `CHANGELOG.md` newest first, one `## x.y.z - YYYY-MM-DD` heading per release; entries use conventional prefixes (`feat(cli):`, `fix(config):`, `docs:`).
- Release 0.4.0 cut (session 07, 2026-10-21): changelog entry + `__version__ = "0.4.0"`; tag to create is `v0.4.0` (not created, no git in sandbox). Entries: `predict --units {m,ft}`, station `datum` (default MSL, shown in `predict --at`), fix(config) data dir defaults to `data/` next to the package instead of cwd.
- No git history in the sandbox: "changes since 0.3.1" were inferred by reading the working tree against the changelog/docs. Verification: `make check` (14 tests, 1 skipped, 0 style problems) and `python -m tidewick --version` -> `0.4.0`.
- Output delivered as `/mnt/session/outputs/tidewick.tar.gz`.
- Known stale doc left for a follow-up `docs:` change: `docs/ARCHITECTURE.md` (config.py bullet) still says data dir defaults to `./data` relative to the working directory; README layout also loosely describes it.
- Related: [[decisions/project-constraints]], [[build/tests]].
