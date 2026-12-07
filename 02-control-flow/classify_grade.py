"""Classify a score from 0 to 100."""


def classify_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def main():
    try:
        score = int(input("Enter your score (0–100): "))
        print(f"Grade: {classify_grade(score)}")
    except ValueError as error:
        print(f"Invalid score: {error}")


if __name__ == "__main__":
    main()
