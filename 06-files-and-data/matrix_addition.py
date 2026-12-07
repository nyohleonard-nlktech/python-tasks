"""Add two 3-by-3 matrices entered by the user."""


def add_matrices(first, second):
    """Return the element-by-element sum of two equally sized matrices."""
    if len(first) != len(second):
        raise ValueError("Matrices must have the same number of rows.")

    result = []
    for first_row, second_row in zip(first, second):
        if len(first_row) != len(second_row):
            raise ValueError("Corresponding rows must have the same length.")
        result.append([a + b for a, b in zip(first_row, second_row)])
    return result


def read_matrix(label):
    print(f"Enter the {label} matrix (3 rows, 3 integers per row):")
    matrix = []
    for row_number in range(1, 4):
        while True:
            try:
                row = [int(value) for value in input(f"Row {row_number}: ").split()]
                if len(row) != 3:
                    print("Please enter exactly three integers.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Please enter integers separated by spaces.")
    return matrix


def main():
    first = read_matrix("first")
    second = read_matrix("second")
    print("Result matrix:")
    for row in add_matrices(first, second):
        print(*row)


if __name__ == "__main__":
    main()
