"""Demonstrate a function with a default argument."""


def hello(to="world"):
    print(f"Hello, {to}!")


def main():
    name = input("What is your name? ").strip()
    if name:
        hello(name)
    else:
        hello()


if __name__ == "__main__":
    main()
