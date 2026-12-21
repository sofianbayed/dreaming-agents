---
name: No third-party dependencies (incl. tests)
description: tidewick has no third-party dependencies, ever, and tests use unittest only (no pytest). Decision record 0001.
sources: [00-maintainer-notes (undated)]
---
- Decided 2026-01-14: no third-party dependencies, ever, including in tests.
- Asked about pytest on 2026-01-14: answer was no; use unittest only.
- This is decision record 0001 (docs/adr/0001-stdlib-only.md, accepted 2025-11). It also says the tool must run from a fresh checkout on Python 3.11 with no package index access. Cost accepted: a little more code in cli.py and stations.py than argparse plus a schema library would need.
- Related: [[python/minimum-version]]
