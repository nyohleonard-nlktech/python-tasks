# Python Learning Lab

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Level](https://img.shields.io/badge/Level-Beginner%20to%20Intermediate-2ea44f) [![Python checks](https://github.com/nyohleonard-nlktech/python-tasks/actions/workflows/python-tests.yml/badge.svg?branch=main)](https://github.com/nyohleonard-nlktech/python-tasks/actions/workflows/python-tests.yml)

A practical, example-driven Python learning repository for students starting computer science and programming. It contains small exercises, worked examples, algorithms, object-oriented programming demonstrations, file handling, and mini-projects.

**Start:** [START_HERE.md](START_HERE.md) · **Study plan:** [LEARNING_ROADMAP.md](LEARNING_ROADMAP.md) · **Student workbook:** [docs/STUDENT_WORKBOOK.md](docs/STUDENT_WORKBOOK.md) · **Teacher guide:** [docs/TEACHER_GUIDE.md](docs/TEACHER_GUIDE.md) · **Help:** [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)

## Learning units

| Unit | Topics |
|---|---|
| [01 – Foundations](01-python-foundations/README.md) | Output, input, strings, types, formatting, command-line arguments |
| [02 – Control flow](02-control-flow/README.md) | Comparisons, Boolean logic, conditionals, loops, validation |
| [03 – Functions](03-functions/README.md) | Parameters, return values, lambda, decorators, unpacking, tests |
| [04 – Data structures](04-data-structures/README.md) | Lists, dictionaries, sets, tuples, sorting, comprehensions |
| [05 – OOP](05-object-oriented-programming/README.md) | Classes, objects, constructors, properties, inheritance, polymorphism |
| [06 – Files and data](06-files-and-data/README.md) | Text/CSV, JSON, regular expressions, APIs, images and math |
| [07 – Algorithms](07-algorithms/README.md) | Searching, recursion, frequency counting, dynamic programming |
| [08 – Mini-projects](08-mini-projects/README.md) | Games, graphics and integrated programs |

## Quick start

Install Python 3.10 or newer. See [installation instructions](docs/INSTALLATION.md). Then:

```bash
git clone https://github.com/nyohleonard-nlktech/python-tasks.git
cd python-tasks
python 01-python-foundations/hello_world.py
```

On Windows, use `py` if `python` is not configured. On Linux, use `python3`.

## How to study

1. Read the unit guide before opening the code.
2. Predict what the program will do.
3. Run it and compare actual output with your prediction.
4. Trace important lines and change one thing at a time.
5. Complete the practice tasks without copying.
6. Explain the program in your own words.

Run scripts from the repository root so relative sample-data paths work as documented.

## Dependencies

Most lessons use the Python standard library. Selected examples use Pillow, Requests, Cowsay, or Pytest. Install optional packages with `python -m pip install -r requirements.txt`. Tkinter and Turtle need a working desktop GUI environment.

## Automated quality checks

Run the automated tests from the repository root:

```bash
python -m pip install pytest
python -m pytest -q
```

GitHub Actions also checks Python syntax and runs the tests on Python 3.10–3.13 whenever code is pushed to `main` or a pull request targets `main`. See [the test guide](tests/README.md) and [workflow](.github/workflows/python-tests.yml). A green check means these automated checks passed; it does not mean every interactive or optional-dependency example has been manually tested.

## Repository map

- `01-...` through `08-...`: ordered learning units.
- `docs/`: installation, glossary, troubleshooting, student workbook, teacher guide, assessment rubric, code style, debugging guide, quick reference, project ideas and learning path.
- `assets/`: sample data, media, and SVG learning diagrams.

Some scripts are small demonstrations and a few older experiments are imperfect; the unit guides identify known unfinished examples. Treat them as material to inspect and improve, not production-ready software.

## Learning resources

- [Student workbook](docs/STUDENT_WORKBOOK.md) – learning record and study method.
- [Teacher guide](docs/TEACHER_GUIDE.md) – suggested 12-week teaching sequence.
- [Assessment rubric](docs/ASSESSMENT_RUBRIC.md) – practical project assessment.
- [Quick reference](docs/QUICK_REFERENCE.md) – common Python syntax.
- [Debugging guide](docs/DEBUGGING_GUIDE.md) – understand common errors.
- [Project ideas](docs/PROJECT_IDEAS.md) – progressively harder projects.
- Each unit now has an `EXERCISES.md` practice sheet alongside its README.

## Contributing

Students can improve explanations, add tests, correct bugs, and contribute beginner-friendly exercises. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Maintainer

Maintained by **Nyoh Leonard**.

## License

No license has been selected. Until an explicit license is added, do not assume permission to reuse or redistribute the code. See [LICENSE_STATUS.md](LICENSE_STATUS.md).
