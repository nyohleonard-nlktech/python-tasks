# Unit 04 – Collections and Structured Data

**Goal:** Store and organise multiple values so programs can work with related information.

- **List:** ordered and changeable; useful for a collection of students.
- **Tuple:** ordered and immutable; useful for a fixed group of values.
- **Dictionary:** maps keys to values; useful for a record with named fields.
- **Set:** stores unique values; useful for finding distinct categories.

![Collection types](../assets/diagrams/collections-overview.svg)

## Example files

| File | What it demonstrates |
|---|---|
| `students_as_dictionaries.py` | List containing student dictionaries |
| `print_student_records.py` | Iterating over records |
| `student_house_dictionary.py` | Mapping names to houses |
| `unique_student_houses.py` | Collecting unique values in a set |
| `filter_students_by_house.py` | List comprehension with a condition |
| `sort_people_by_name.py` | Sorting dictionaries with a lambda key |
| `read_names_reverse_sorted.py` | Reading and sorting text records |
| `read_names_sorted.py` | Sorting file lines |

Example record: `{"name": "Amina", "house": "Bamenda"}`. A list can hold many such dictionaries.

## Practice

1. Create a list of five student dictionaries.
2. Print only students in Computer Engineering.
3. Build a set of the departments represented.
4. Sort the records alphabetically by student name.

A dictionary key is not the same as a list index: lists use positions; dictionaries use keys.
