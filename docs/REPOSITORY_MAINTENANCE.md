# Repository Maintenance

## Before merging or publishing changes
- Run `python -m compileall -q .` for syntax checks.
- Install test dependencies with `python -m pip install -r requirements.txt`.
- Run `python -m pytest -q`.
- Run each interactive program manually when its behaviour changes.
- Check all README links and sample-data paths.
- Confirm no API keys, credentials or private data were added.

## Adding a new example
1. Put it in the most relevant numbered unit.
2. Use a descriptive filename.
3. Add a module docstring.
4. Add docstrings to reusable functions and classes.
5. Keep interactive execution under `if __name__ == "__main__":`.
6. Add tests for reusable logic.
7. Add a short entry to the unit README.
8. Explain dependencies and sample input.

## Dependency policy
Keep core learning examples close to the Python standard library. Optional packages should be clearly marked and should not prevent unrelated units from running.

## Compatibility
The automated workflow currently targets Python 3.10–3.13. Avoid syntax that requires a newer interpreter unless the compatibility target is deliberately updated.
