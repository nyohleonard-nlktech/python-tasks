"""Demonstrate class methods and object behaviour with a Student class."""


VALID_HOUSES = {"bafoussam", "mile4", "bamenda", "douala"}


class Student:
    """Represent a student and a simple patronus choice."""

    def __init__(self, name, house, patronus):
        """Create a student after validating required details."""
        name = name.strip()
        house = house.strip().lower()
        if not name:
            raise ValueError("Missing name.")
        if house not in VALID_HOUSES:
            raise ValueError("Invalid house.")
        self.name = name
        self.house = house
        self.patronus = patronus.strip().upper()

    def __str__(self):
        """Return a short description of the student."""
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        """Collect details interactively and construct a Student."""
        name = input("Name: ")
        house = input("House: ")
        patronus = input("Patronus (A, B or C): ")
        return cls(name, house, patronus)

    def charm(self):
        """Return a symbol associated with the selected patronus code."""
        charms = {"A": "💥", "B": "💢", "C": "💘"}
        return charms.get(self.patronus, "💫")


def main():
    """Create a student through the class method and show its charm."""
    try:
        student = Student.get()
        print(student)
        print(student.charm())
    except ValueError as error:
        print(f"Could not create student: {error}")


if __name__ == "__main__":
    main()
