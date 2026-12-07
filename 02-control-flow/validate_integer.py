"""Ask repeatedly until the user enters a valid integer."""


def get_integer():
    while True:
        try:
            return int(input("Enter an integer: "))
        except ValueError:
            print("That was not a whole number. Try again.")


def main():
    number = get_integer()
    print(f"You entered {number}.")


if __name__ == "__main__":
    main()
