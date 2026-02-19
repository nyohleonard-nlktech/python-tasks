def decimal_to_any_base(decimal_number, base):
    # Digits used for bases up to 36
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # Special case
    if decimal_number == 0:
        return "0"

    result = ""

    while decimal_number > 0:
        remainder = decimal_number % base
        result = digits[remainder] + result
        decimal_number = decimal_number // base

    return result


def get_integer(prompt):
    while True:
        try:
            num = int(input(prompt))
            if num >= 0:
                return num
            else:
                print("Enter a non-negative integer.")
        except ValueError:
            print("Invalid input. Enter an integer.")


def main():
    print("BASE 10 TO ANY BASE CONVERTER")

    decimal_number = get_integer("Enter a decimal number (base 10): ")
    base = get_integer("Enter target base (2 to 36): ")

    if base < 2 or base > 36:
        print("Base must be between 2 and 36.")
        return

    converted = decimal_to_any_base(decimal_number, base)
    print(f"{decimal_number} in base {base} is {converted}")


if __name__ == "__main__":
    main()
