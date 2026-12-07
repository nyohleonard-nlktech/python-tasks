"""Read exactly one name from the command line.

Run:
    python 01-python-foundations/command_line_name.py Ada

sys.argv[0] is the script name; sys.argv[1] is the first user argument.
"""


import sys


def main():
    """Validate the number of arguments and greet the supplied name."""
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python command_line_name.py NAME")

    name = sys.argv[1].strip()
    if not name:
        raise SystemExit("Please provide a non-empty name.")

    print(f"Hello, my name is {name}.")


if __name__ == "__main__":
    main()
