"""Convert positive integers to standard Roman numerals (1–3999)."""


def decimal_to_roman(number):
    """Convert an integer from 1 through 3999 to a Roman numeral."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("Number must be an integer.")
    if not 1 <= number <= 3999:
        raise ValueError("Number must be between 1 and 3999.")

    values = (
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    )

    result = []
    for value, numeral in values:
        count, number = divmod(number, value)
        result.append(numeral * count)
    return "".join(result)


def main():
    try:
        number = int(input("Enter a whole number (1–3999): "))
        print(f"Roman numeral: {decimal_to_roman(number)}")
    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
