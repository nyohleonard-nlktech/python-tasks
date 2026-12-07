"""Convert a non-negative decimal integer to a base from 2 through 36."""


def decimal_to_any_base(decimal_number, base):
    """Return the representation of decimal_number in the requested base.

    Digits 0–9 and A–Z represent values 0–35. The function accepts
    non-negative integers and bases from 2 through 36.
    """
    if type(decimal_number) is not int or decimal_number < 0:
        raise ValueError("The decimal number must be a non-negative integer.")
    if type(base) is not int or not 2 <= base <= 36:
        raise ValueError("The target base must be an integer from 2 to 36.")

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if decimal_number == 0:
        return "0"

    result = ""
    while decimal_number > 0:
        remainder = decimal_number % base
        result = digits[remainder] + result
        decimal_number //= base

    return result


def get_integer(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num >= 0:
                return num
            print("Enter a non-negative integer.")
        except ValueError:
            print("Invalid input. Enter an integer.")


def main():
    print("BASE 10 TO ANY BASE CONVERTER")
    decimal_number = get_integer("Enter a decimal number (base 10): ")
    base = get_integer("Enter target base (2 to 36): ")

    if not 2 <= base <= 36:
        print("Base must be between 2 and 36.")
        return

    converted = decimal_to_any_base(decimal_number, base)
    print(f"{decimal_number} in base {base} is {converted}")


if __name__ == "__main__":
    main()
