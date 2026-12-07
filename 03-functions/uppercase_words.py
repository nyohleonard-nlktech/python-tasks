"""Print any number of words in uppercase."""


def yell(*words):
    """Return the supplied words in uppercase, separated by spaces."""
    return " ".join(word.upper() for word in words)


def main():
    print(yell("This", "is", "Python"))
    print(yell("Functions", "are", "reusable"))


if __name__ == "__main__":
    main()
