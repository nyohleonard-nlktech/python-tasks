"""Demonstrate importing a function and sorting names."""


def main():
    names = []

    for _ in range(3):
        name = input("Enter a name: ").strip()
        if name:
            names.append(name)

    for name in sorted(names, key=str.casefold):
        print(f"Hello, {name}")


if __name__ == "__main__":
    main()
