"""Read a word and display a normalized lowercase version."""


def normalize_text(text):
    """Remove surrounding whitespace and convert text to lowercase."""
    return text.strip().lower()


def main():
    """Collect text from the user and display the normalized result."""
    word = input("What is your word? ")
    print(f"Your word is: {normalize_text(word)}")


if __name__ == "__main__":
    main()
