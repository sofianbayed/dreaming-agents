---
name: Release process
description: Releases are manual: changelog, bump __version__, tag; no CI publishing yet. Includes the 0.4.0 release record.
sources: [00-maintainer-notes, sesn_example07]
---
- Releases are cut by hand (as of 2026-03-03): add changelog entry, bump `__version__`, tag `vX.Y.Z`.
- Steps per CONTRIBUTING.md: `CHANGELOG.md` newest first, heading `## x.y.z - YYYY-MM-DD`; set `__version__` in `tidewick/__init__.py`; tag `vX.Y.Z`.
- There is no CI publish step. "Set up publishing" is an open item with no owner.
- No `.git` in the extracted tarball: no tag is created; just tell the user the tag name (e.g. `v0.4.0`). With no git history, derive changes by reading code/tests against the changelog.
- Verify after bump: `make check` (14 tests, 1 skipped; 0 style problems) and `python -m tidewick --version`.
- Release 0.4.0 (2026-10-21, session 07): changelog covers `predict --units` (feat cli), optional station `datum` defaulting to MSL shown in `predict --at` (feat stations), and `config.data_dir()` default now relative to the package, not cwd (fix config). Version bumped 0.3.1 -> 0.4.0; tag to apply: `v0.4.0` (not created). Output tarball: /mnt/session/outputs/tidewick.tar.gz.
- Follow-up left undone: `docs/ARCHITECTURE.md` (and README-style notes) still say data dir is `./data` relative to the working directory; stale after the config fix.
- Related: [[decisions/python-and-dependencies]], [[project/tidewick-overview]], [[project/units-option]], [[project/datum-field]]
