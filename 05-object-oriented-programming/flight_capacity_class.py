"""Model a flight and prevent it from accepting more passengers than seats."""


class Flight:
    """Represent a flight with a fixed passenger capacity."""

    def __init__(self, capacity):
        """Create an empty flight with a positive seat capacity."""
        if not isinstance(capacity, int) or isinstance(capacity, bool):
            raise TypeError("Capacity must be an integer.")
        if capacity < 0:
            raise ValueError("Capacity cannot be negative.")
        self.capacity = capacity
        self.passengers = []

    def add_passenger(self, name):
        """Add a non-empty passenger name if a seat is available."""
        name = name.strip()
        if not name:
            raise ValueError("Passenger name cannot be empty.")
        if self.open_seats() == 0:
            return False
        self.passengers.append(name)
        return True

    def open_seats(self):
        """Return the number of seats that have not been occupied."""
        return self.capacity - len(self.passengers)


def main():
    """Try to add four passengers to a flight with three seats."""
    flight = Flight(3)
    people = ["Harry", "Ron", "Hermione", "Ginny"]

    for person in people:
        if flight.add_passenger(person):
            print(f"Added {person} successfully.")
        else:
            print(f"No available seat for {person}.")


if __name__ == "__main__":
    main()
