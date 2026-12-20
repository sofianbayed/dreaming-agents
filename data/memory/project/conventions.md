---
name: tidewick contributing conventions
description: Rules from CONTRIBUTING.md for tidewick (stdlib only, style limits, commits, releases, frozen legacy parser) plus the station id convention (lowercase kebab-case, underscores declined).
sources: [01-orientation (2026-10-21 02:17), 00-maintainer-notes (undated)]
---
- Python 3.11 is the floor. Use only the standard library, in the package and in the tests (ADR 0001). The tests use unittest.
- Keep changes small: one concern per change, with a test.
- Commit messages are conventional: `feat(cli): ...`, `fix(predict): ...`, `docs: ...`.
- `make check` enforces lines of at most 100 characters, no `print()` in the package outside `cli.py`, and a module docstring in every `tidewick/*.py`.
- Station ids are lowercase kebab-case. They are also the file names under `data/constituents/`. The constituents file's `station` field must match the id (enforced since 0.3.1).
- 2026-02-02 (00-maintainer-notes): station ids are lowercase kebab-case and double as file names. A request to allow underscores was declined; don't propose it again.
- Releases: add a CHANGELOG.md entry (newest first, heading `## x.y.z - YYYY-MM-DD`), set `__version__` in `tidewick/__init__.py`, and tag `vX.Y.Z`.
- `tidewick/legacy_parser.py` reads the retired 0.x text format. It is FROZEN. Don't extend it and don't depend on it from new code. It will be deleted once the last 0.x data files are converted.
- ADR 0002: station data stays as per-station JSON files. Revisit only if cross-station queries become necessary.

Related: [[project/overview]], [[build/tests]], [[decisions/legacy-parser]], [[decisions/python-and-dependencies]], [[decisions/time-handling]], [[release/process]].
