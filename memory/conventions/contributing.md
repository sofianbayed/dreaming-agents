---
name: tidewick contribution conventions
description: Rules from CONTRIBUTING.md for tidewick: stdlib only, Python 3.11, make check before sending, commit message form, frozen legacy parser.
sources: [03-units-flag (2026-10-21 02:19), 01-orientation (2026-10-21 02:17)]
---
- Python 3.11 minimum. Standard library only, in the package and the tests (see ADR 0001 in [[project/overview]]).
- One concern per change, with a test.
- Commit messages: conventional form, e.g. `feat(cli): ...`, `fix(predict): ...`, `docs: ...`.
- Run `make check` before sending a change (see [[build/tests]]; no environment variables needed since 2026-10-21).
- Style rules enforced by tools/check_style.py: lines <= 100 chars; no print() in tidewick/ outside cli.py; module docstring in every tidewick/ file.
- Station ids: lowercase kebab-case (regex `^[a-z0-9]+(-[a-z0-9]+)*$`); they are the file names under data/constituents/. The file's `station` field must match its file name (enforced by `stations.load` since 0.3.1, per CHANGELOG).
- CHANGELOG.md is newest first. Before the 0.4.0 release work, the top entry was 0.3.1 - 2026-02-11. Previously (2026-10-21 02:19): verified top entry was 0.3.1. Since 2026-10-21 02:25 (working tree, release/0-4-0), the top entry is `## 0.4.0 - 2026-10-21`.
- Releases: add a `## x.y.z - YYYY-MM-DD` entry at the top of CHANGELOG.md, set `__version__` in tidewick/__init__.py, tag `vX.Y.Z`.
- tidewick/legacy_parser.py (retired 0.x text format) is frozen. Do not extend it or make new code depend on it.
