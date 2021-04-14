# py-scripts

Safe file utilities for batch renaming and checksums.

## Scope

Plan filename changes without touching files; reject collisions before applying. SHA-256 runs in bounded memory.

## Layout

```text
.github/workflows/ci.yml
pyproject.toml
src/py_scripts/__init__.py
src/py_scripts/__main__.py
src/py_scripts/core.py
tests/test_core.py
```

## Run locally

Requires Python 3.11+. Create a virtual environment, activate it, then run:

```sh
python -m pip install -e ".[test]"
python -m py_scripts hash README.md
python -m pytest -q
```

## Verification and limitations

Rename application is intended for a private directory without concurrent changes; multi-file operations are not transactional.

Verification command:

```sh
python -m pytest -q
```

**Local verification:** 2 local pytest tests passed. See the limitations above for checks that require another runtime or service.

Project status: local portfolio project / reference implementation.
