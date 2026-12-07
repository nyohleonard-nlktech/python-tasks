"""Format a name and support the 'Surname, First name' convention."""


def format_name(name):
    """Convert 'Surname, First name' to 'First name Surname'.

    Names that do not contain a comma are returned with surrounding
    whitespace removed.
    """
    parts = [part.strip() for part in name.split(",", maxsplit=1)]
    if len(parts) == 2 and all(parts):
        return f"{parts[1]} {parts[0]}"
    return name.strip()


def main():
    """Ask for a name and print a greeting."""
    name = input("What is your name? ")
    print(f"Hello, {format_name(name)}")


if __name__ == "__main__":
    main()
