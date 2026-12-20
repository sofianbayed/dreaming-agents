---
name: Python version and dependency policy
description: Minimum Python is 3.11 through at least end of 2026; zero third-party dependencies, tests use unittest only.
sources: [00-maintainer-notes (undated)]
---
- 2026-01-14: Python 3.11 is the minimum until at least end of 2026. Pattern matching (`match`) is fine; do not use 3.12 features yet.
- 2026-01-14: No third-party dependencies, ever, including in tests. pytest was asked about and rejected: use `unittest` only (decision record 0001).
