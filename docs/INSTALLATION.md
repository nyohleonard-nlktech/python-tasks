# Installing Python

## Windows 10/11

1. Download Python 3 from https://www.python.org/downloads/.
2. Run the installer. Enable **Add Python to PATH** if offered.
3. Open PowerShell or Command Prompt.
4. Verify with `py --version` and `py -m pip --version`.

Run examples with `py path\to\lesson.py`.

## Ubuntu / Linux

Use your distribution's supported package manager or official Python guidance. Verify with `python3 --version` and `python3 -m pip --version`. Run examples with `python3 path/to/lesson.py`.

## macOS

Install a current Python 3 release from https://www.python.org/downloads/macos/ or a trusted package manager. Verify with `python3 --version`.

## Optional virtual environment

From the repository root:

```bash
python -m venv .venv
```

Activate on Windows PowerShell with `.venv\Scripts\Activate.ps1`; activate on Linux/macOS with `source .venv/bin/activate`.

Install optional dependencies only when needed:

```bash
python -m pip install -r requirements.txt
```

If `python` is unavailable, use `py` or `python3` as appropriate.
