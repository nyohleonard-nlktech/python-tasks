"""Read student records from the sample CSV file."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "assets" / "sample-data" / "student.csv"


def main():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        for name, house in reader:
            print(f"{name} is in {house}")


if __name__ == "__main__":
    main()
