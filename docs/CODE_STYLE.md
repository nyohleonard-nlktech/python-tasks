# Python Code Style and Documentation Standard

This repository uses beginner-friendly Python conventions. Prefer clarity over cleverness.

## File structure
A typical executable script should follow this order:

1. Module docstring explaining the program.
2. Imports.
3. Constants.
4. Small reusable functions.
5. A `main()` function for interactive program flow.
6. The guarded entry point:

```python
if __name__ == "__main__":
    main()
```

The guard allows a file to be imported for testing without immediately prompting for input or printing output.

## Naming
- `snake_case` for variables and functions.
- `PascalCase` for classes.
- `UPPER_SNAKE_CASE` for constants.
- Use names that explain meaning: `student_count` is better than `x`.

## Comments and docstrings
- A module docstring explains the file's purpose.
- A function docstring explains what it does, important parameters, return value and exceptions when these are not obvious.
- Comments should explain *why* a non-obvious decision exists, not repeat the next line.
- Keep comments accurate when code changes.
- Avoid excessive comments on obvious statements.

## Functions
- Prefer one clear responsibility per function.
- Return values when callers need to use the result.
- Keep input/output at the program boundary where practical.
- Validate inputs when invalid values could cause confusing behaviour.

## Errors
- Catch specific exceptions, such as `ValueError`, rather than using a bare `except:`.
- Do not hide errors silently.
- Use helpful error messages.

## Dependencies
- Prefer the Python standard library for introductory examples.
- Document optional dependencies and installation commands.
- Do not require an API key for a core beginner exercise.

## Tests
- Test normal cases, boundary cases and invalid inputs.
- Keep tests deterministic; avoid relying on live network services.
- Use pytest for automated tests.
