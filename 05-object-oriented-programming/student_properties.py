"""Demonstrate classes, properties and validation with a Student object."""


VALID_HOUSES = {"bafoussam", "mile4", "bamenda", "douala"}


class Student:
    """Represent a student with a validated name and house."""

    def __init__(self, name, house):
        """Create a student and validate both attributes."""
        self.name = name
        self.house = house

    def __str__(self):
        """Return a readable description of the student."""
        return f"{self.name} from {self.house}"

    @property
    def name(self):
        """Return the student's name."""
        return self._name

    @name.setter
    def name(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Missing name.")
        self._name = name

    @property
    def house(self):
        """Return the student's house."""
        return self._house

    @house.setter
    def house(self, house):
        normalized = house.strip().lower()
        if normalized not in VALID_HOUSES:
            raise ValueError("Invalid house.")
        self._house = normalized


def main():
    """Collect student details and display the resulting object."""
    try:
        student = Student(input("Name: "), input("House: "))
        print(student)
    except ValueError as error:
        print(f"Could not create student: {error}")


if __name__ == "__main__":
    main()
