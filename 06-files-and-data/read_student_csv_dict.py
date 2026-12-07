"""Read student records from CSV using column names."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "assets" / "sample-data" / "students.csv"


def main():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(f"{row['name']} is in {row['house']}")


if __name__ == "__main__":
    main()
