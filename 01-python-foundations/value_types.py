"""Demonstrate common Python data types.

The type() function reports the type of a value. These examples show
integers, floating-point numbers, strings, Booleans, lists and tuples.
"""


def main():
    """Print example values and their types."""
    examples = [42, 3.14, "Python", True, [1, 2, 3], (1, 2, 3)]
    for value in examples:
        print(f"{value!r} has type {type(value).__name__}")


if __name__ == "__main__":
    main()
