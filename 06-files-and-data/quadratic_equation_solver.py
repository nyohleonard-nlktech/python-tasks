"""Solve ax² + bx + c = 0, including complex roots."""

import cmath


def solve_quadratic(a, b, c):
    """Return both roots of a quadratic equation.

    Raises:
        ValueError: If a is zero because the equation is not quadratic.
    """
    if a == 0:
        raise ValueError("The coefficient 'a' must not be zero.")

    discriminant = b**2 - 4 * a * c
    root = cmath.sqrt(discriminant)
    return (
        (-b + root) / (2 * a),
        (-b - root) / (2 * a),
    )


def main():
    print("Solve ax² + bx + c = 0")
    try:
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
        c = float(input("Enter c: "))
        roots = solve_quadratic(a, b, c)
        print(f"Root 1: {roots[0]}")
        print(f"Root 2: {roots[1]}")
    except ValueError as error:
        print(f"Invalid equation or input: {error}")


if __name__ == "__main__":
    main()
