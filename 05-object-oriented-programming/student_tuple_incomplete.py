"""Collect a student's name and house as a tuple."""


def get_student():
    name = input("Name: ").strip()
    house = input("House: ").strip()
    return name, house


def main():
    name, house = get_student()
    print(f"{name} from {house}")


if __name__ == "__main__":
    main()
