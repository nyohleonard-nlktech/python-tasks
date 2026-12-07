# Automated tests

This folder contains small checks for reusable examples in the learning units.

## Run the tests

From the repository root:

```bash
python -m pip install pytest
python -m pytest -q
```

Pytest reports each failed assertion and the file/line where it failed. A passing test run ends with a summary such as `28 passed`.

## What is covered?

- Squaring positive, negative, and zero values.
- Grade boundaries and invalid scores.
- Bank-account deposits, withdrawals, and invalid transactions.
- Iterative and recursive linear search, including empty lists and missing values.
- Decimal-to-base conversion, including invalid bases and negative values.

The workflow in `.github/workflows/python-tests.yml` runs these tests and checks Python syntax on Python 3.10, 3.11, 3.12, and 3.13.

## Add a test

Write a function whose name starts with `test_`. Use `assert actual == expected` to check a result. Use `pytest.raises(ExpectedError)` when the correct behaviour is to raise an exception.
