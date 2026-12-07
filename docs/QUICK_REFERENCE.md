# Python Quick Reference

## Output and comments
```python
print("Hello")
# This is a comment
```

## Variables and types
```python
name = "Ada"       # str
age = 20           # int
height = 1.72      # float
is_student = True  # bool
```

## Input and conversion
```python
age = int(input("Age: "))
price = float(input("Price: "))
```

## Conditions
```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

## Loops
```python
for number in range(5):
    print(number)

while True:
    answer = input("Continue? ")
    if answer == "no":
        break
```

## Functions
```python
def square(number):
    """Return the square of a number."""
    return number ** 2
```

## Collections
```python
names = ["Ada", "Grace"]       # list
point = (3, 4)                 # tuple
unique_ids = {10, 20, 30}      # set
student = {"name": "Ada"}      # dictionary
```

## Files
```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Hello\n", encoding="utf-8")
content = path.read_text(encoding="utf-8")
```

## Classes
```python
class Student:
    """Represent one student."""

    def __init__(self, name):
        self.name = name
```

## Testing
```bash
python -m pip install pytest
python -m pytest -q
```

## Useful built-ins
- `len(value)`: number of items.
- `type(value)`: object's type.
- `sum(numbers)`: total.
- `min(values)` / `max(values)`: smallest/largest.
- `sorted(values)`: new sorted list.
- `enumerate(values)`: index and value.
- `zip(a, b)`: pair items from iterables.
- `range(start, stop)`: integer sequence.
