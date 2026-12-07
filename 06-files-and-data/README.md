# Unit 06 – Files, Data and External Libraries

**Goal:** Read and write information outside a program's variables and communicate with other formats and services.

## Concepts

- Text files: `open()`, reading, writing, appending, and `with`.
- CSV: rows and columns for tabular records.
- JSON: structured data commonly used by web APIs.
- Regular expressions: pattern matching in text.
- HTTP requests: asking a remote service for data.
- Third-party packages: libraries that extend Python.
- Image files and mathematical utilities.

## Example files

| File | What it demonstrates |
|---|---|
| `read_student_csv.py` | Reading CSV records |
| `read_student_csv_dict.py` | Reading rows by column name |
| `append_student_csv.py` | Appending a CSV record |
| `create_animated_gif.py` | Combining images with Pillow |
| `search_itunes_api.py` | HTTP request and JSON response |
| `cowsay_message.py` | Third-party terminal package |
| `matrix_addition.py` | Reading and adding matrix rows |
| `quadratic_equation_solver.py` | Discriminant and roots |
| `decimal_to_base_converter.py` | Repeated division and remainders |
| `decimal_to_roman_numerals.py` | Greedy numeral conversion |

The sample text and CSV files are stored in `assets/sample-data/`. The scripts resolve those paths relative to their own location.

Install optional packages with `python -m pip install requests pillow cowsay`. The iTunes API example needs internet access; image conversion needs valid image files passed as command-line arguments.

## Practice

Save three names to a text file, sort them, save student records as CSV, and read the CSV back. Explain why missing files and malformed input should be handled.

Never hard-code passwords or API keys in a lesson. External services can change or become unavailable.
