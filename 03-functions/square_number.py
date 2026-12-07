"""Calculate the square of a number."""


def square(number):
    """Return number multiplied by itself."""
    return number * number


def main():
    try:
        number = int(input("Enter a whole number: "))
        print(f"{number} squared is {square(number)}.")
    except ValueError:
        print("Please enter a valid whole number.")


if __name__ == "__main__":
    main()
