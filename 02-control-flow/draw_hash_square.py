"""Print a square made of hash symbols."""


def print_square(size):
    """Print a size-by-size square. Size must be a non-negative integer."""
    if not isinstance(size, int) or isinstance(size, bool):
        raise TypeError("Size must be an integer.")
    if size < 0:
        raise ValueError("Size cannot be negative.")

    for _ in range(size):
        print("#" * size)


def main():
    print_square(4)


if __name__ == "__main__":
    main()
