# Unit 03 – Functions and Reusable Code

**Goal:** Break programs into small named tasks that can be called and tested.

A function is defined with `def`. Parameters receive input values. `return` sends a result back to the caller. A function that only prints does not automatically return the printed text.

Other examples introduce default parameters, `*args`, `**kwargs`, argument unpacking, lambda expressions, decorators, and unit tests.

![Function call flow](../assets/diagrams/function-flow.svg)

## Example files

| File | What it demonstrates |
|---|---|
| `double_number.py` | Function returning twice a number |
| `square_number.py` | Separating calculation from input/output |
| `calculate_statistics.py` | Python statistics module |
| `random_examples.py` | Random numbers and shuffling |
| `meow_function.py` | Returning repeated text |
| `greeting_functions.py` | Defining and importing functions |
| `default_greeting.py` | Default parameter |
| `uppercase_words.py` | Variable arguments and mapping |
| `decorator_example.py` | Wrapping a function with a decorator |
| `sort_people_lambda.py` | Lambda sorting key |
| `unpack_function_arguments.py` | Unpacking a list into positional arguments |
| `keyword_arguments.py` | Keyword arguments and `**kwargs` |
| `test_calculator.py` | Pytest tests for square() |

Run tests from the repository root: `python -m pytest`.

## Practice

1. Write `cube(number)` that returns the cube of a number.
2. Write `is_even(number)` that returns a Boolean.
3. Write a function that accepts a list and returns its largest number.
4. Write at least three tests for the largest-number function.

Do not confuse `print(result)` with `return result`: printing displays a value; returning makes it available to other code.
