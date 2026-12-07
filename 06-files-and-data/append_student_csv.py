"""Ask for a student and append the record to a CSV file."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "assets" / "sample-data" / "students.csv"


def main():
    name = input("Student name: ").strip()
    house = input("House or department: ").strip()
    if not name or not house:
        raise SystemExit("Both fields are required.")

    file_exists = DATA_FILE.exists()
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "house"])
        if not file_exists or DATA_FILE.stat().st_size == 0:
            writer.writeheader()
        writer.writerow({"name": name, "house": house})
    print(f"Saved {name}.")


if __name__ == "__main__":
    main()
