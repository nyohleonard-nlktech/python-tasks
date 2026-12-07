"""Find the most frequent character in a piece of text."""


def highest_frequency_character(text):
    """Return (character, count); return (None, 0) for empty text.

    If several characters tie, the one appearing first in the text wins.
    """
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    if not text:
        return None, 0

    frequencies = {}
    for character in text:
        frequencies[character] = frequencies.get(character, 0) + 1

    character = max(frequencies, key=frequencies.get)
    return character, frequencies[character]


def main():
    text = input("Enter some text: ")
    character, count = highest_frequency_character(text)
    if character is None:
        print("You did not enter any text.")
    else:
        print(f"The most frequent character is {character!r} ({count} times).")


if __name__ == "__main__":
    main()
