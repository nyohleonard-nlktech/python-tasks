"""Demonstrate a function that doubles a number."""


def double(number):
    return number * 2


def main():
    try:
        number = int(input("Enter a whole number: "))
        print(f"Double {number} is {double(number)}.")
    except ValueError:
        print("Please enter a valid whole number.")


if __name__ == "__main__":
    main()
