# Common Python Problems

## “python is not recognized” / “command not found”
Python may not be installed or may not be on PATH. On Windows try `py --version`; on Linux/macOS try `python3 --version`. See [installation](INSTALLATION.md).

## SyntaxError
Check quotation marks, brackets, colons after `if`, `for`, `while`, and `def`, and whether a line is incomplete.

## IndentationError
Python uses indentation to define blocks. Use four spaces consistently and do not mix tabs and spaces.

## NameError
A name is used before it is defined or its spelling/capitalisation differs. `score` and `Score` are different names.

## TypeError
An operation received an unsuitable type. Convert terminal input with `int()` or `float()` before numeric calculations.

## ValueError
A conversion was attempted but the text was not a valid value. Use `try/except ValueError` for expected invalid input.

## ModuleNotFoundError
A package may not be installed in the interpreter running the program. Install it with `python -m pip install package_name` and check the editor's selected interpreter.

## FileNotFoundError
Run examples from the repository root and check the exact file name and path.

## A window opens and closes immediately
Run the script from a terminal instead of double-clicking it.

## How to ask for help
Share the exact command, complete error message, relevant code, expected behaviour, and actual behaviour. Never share passwords, API keys, or private tokens.
