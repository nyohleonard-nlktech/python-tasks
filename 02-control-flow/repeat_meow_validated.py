"""Ask for a positive number and print that many meows."""


def get_number():
    while True:
        try:
            number = int(input("Enter a positive integer: "))
            if number > 0:
                return number
            print("The number must be greater than zero.")
        except ValueError:
            print("Please enter a valid whole number.")


def meow(number):
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("Number of meows must be an integer.")
    if number < 0:
        raise ValueError("Number of meows cannot be negative.")

    for _ in range(number):
        print("meow")


def main():
    meow(get_number())


if __name__ == "__main__":
    main()
