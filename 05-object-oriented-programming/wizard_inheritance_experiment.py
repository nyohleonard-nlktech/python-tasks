"""A small, runnable example of inheritance."""


class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Name cannot be empty.")
        self.name = name


class Student(Wizard):
    def __init__(self, name, house):
        super().__init__(name)
        self.house = house


class Professor(Wizard):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject


def main():
    student = Student("Harry", "Gryffindor")
    professor = Professor("Minerva", "Transfiguration")
    print(f"{student.name} belongs to {student.house}.")
    print(f"{professor.name} teaches {professor.subject}.")


if __name__ == "__main__":
    main()
