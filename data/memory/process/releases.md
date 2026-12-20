---
name: Release process
description: Releases are manual (changelog, bump __version__, tag vX.Y.Z); 0.4.0 cut 2026-10-21 (tag not created, no git); no CI publishing exists and setting it up is unowned.
sources: [00-maintainer-notes (undated), 07-release-0-4-0 (2026-10-21 02:25)]
---
- Release 0.4.0 (2026-10-21, 07-release-0-4-0): added `## 0.4.0 - 2026-10-21` at top of CHANGELOG.md (format: `## x.y.z - YYYY-MM-DD`, bullets `feat(scope): ...`/`fix(scope): ...`), set `__version__ = "0.4.0"`, verified with `make check` and `python -m tidewick --version` → `0.4.0`. Tag to create: `v0.4.0` (not created: no git in the sandbox; user asked only to be told the name). Repacked to `/mnt/session/outputs/tidewick.tar.gz`.
- 0.4.0 contents: `predict --units m|ft` ([[features/units-option]]); optional station `datum` (default MSL) shown in `predict --at`; fix: default data dir now package-relative instead of cwd-relative.
- No git history: changes since the last release were found by reading code/tests/file mtimes against the changelog.
- Follow-up noted: `docs/ARCHITECTURE.md` (config.py bullet) still describes the cwd-relative default; needs a `docs:` change. README also not updated for `--units`.
- As of 2026-03-03, releases are cut by hand:
  1. Add a changelog entry.
  2. Bump `__version__`.
  3. Tag `vX.Y.Z`.
- No CI publish step exists. "Set up publishing" is an open item with no owner.
