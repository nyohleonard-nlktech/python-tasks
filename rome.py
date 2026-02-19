def roman_to_decimal(decimal_num):
    # Overline for numbers > 3999
    def overline(char):
        return char + '\u0305'

    # Normal Roman numerals
    roman_values = ['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
    values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]

    # Extended for >3999 (overline)
    roman_values1 = ['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV']
    values1 = [1000000, 900000, 500000, 400000, 100000, 90000, 50000, 40000, 10000, 9000, 5000, 4000]

    roman_numeral = ""

    # For numbers ≥4000
    if decimal_num >= 4000:
        for i in range(len(values1)):
            num_appearance = decimal_num // values1[i]
            roman_numeral += overline(roman_values1[i]) * num_appearance
            decimal_num -= values1[i] * num_appearance

    # Normal Roman numerals
    for i in range(len(values)):
        num_appearance = decimal_num // values[i]
        roman_numeral += roman_values[i] * num_appearance
        decimal_num -= values[i] * num_appearance

    return roman_numeral


def get_integer():
    while True:
        try:
            num = int(input("Enter the decimal number: "))
            if num > 0:
                return num
            else:
                print("Enter a number greater than 0!")
        except ValueError:
            print("Invalid input! Please enter an integer.")


num = get_integer()
output = roman_to_decimal(num)
print(f"The Roman representation of {num} is {output}")
