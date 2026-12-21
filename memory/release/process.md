---
name: Release process
description: Releases are cut by hand (changelog entry, bump __version__, tag vX.Y.Z); there is no CI publish step yet, and publishing automation is an unowned open item.
sources: [00-maintainer-notes (undated), 07-release-0-4-0 (2026-10-21 02:25)]
---
- As of 2026-03-03, releases are cut by hand:
  1. Add a changelog entry.
  2. Bump `__version__`.
  3. Tag `vX.Y.Z`.
- Applied for 0.4.0 (2026-10-21 02:25): steps 1 and 2 done in the working tree; tag `v0.4.0` not created (no git in the upload). See [[release/0-4-0]].
- There is no CI publish step yet.
- "Set up publishing" is an open item with no owner.
