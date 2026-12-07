"""Split a sentence into words and display them with pauses."""


def main():
    sentence = input("Enter a sentence: ")
    words = sentence.split()
    for word in words:
        print(word, end="... ")


if __name__ == "__main__":
    main()
