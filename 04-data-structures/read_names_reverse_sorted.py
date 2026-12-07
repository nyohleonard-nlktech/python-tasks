"""Read the sample names file and print names in reverse alphabetical order."""

from pathlib import Path

NAMES_FILE = Path(__file__).resolve().parents[1] / "assets" / "sample-data" / "names.txt"


def main():
    with NAMES_FILE.open(encoding="utf-8") as file:
        for name in sorted((line.strip() for line in file if line.strip()), reverse=True):
            print(f"Hello, {name}")


if __name__ == "__main__":
    main()
