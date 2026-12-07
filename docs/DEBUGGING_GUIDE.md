# Beginner Debugging Guide

Debugging is the process of finding and correcting the cause of a program's unexpected behaviour.

## A reliable debugging process
1. Read the complete error message.
2. Identify the file and line number.
3. Reproduce the problem with the smallest input possible.
4. Check the values of relevant variables.
5. Trace the program one step at a time.
6. Change one thing at a time.
7. Run the program again and confirm the fix.

## Common Python errors

| Error | Typical cause | What to check |
|---|---|---|
| SyntaxError | Invalid Python grammar | Missing colon, bracket or quote |
| IndentationError | Inconsistent indentation | Align statements inside blocks |
| NameError | Unknown variable or function | Spelling, scope and definition order |
| TypeError | Operation used with incompatible types | Convert or validate the value |
| ValueError | Correct type but unacceptable value | Validate ranges and formats |
| IndexError | List index outside available positions | Check length and index |
| KeyError | Dictionary key does not exist | Check membership or use `.get()` |
| FileNotFoundError | File path is incorrect | Check working directory and path |
| ZeroDivisionError | Dividing by zero | Validate the denominator |

## Print debugging
Temporarily print important values:

```python
print("DEBUG:", "total =", total, "count =", count)
```

Remove temporary debug output before submitting polished work.

## Trace a loop
Create a small table with columns for the loop counter, current value and result. This makes repeated operations easier to understand.

## Ask better debugging questions
Instead of saying "my code does not work", include:
- What you expected.
- What actually happened.
- The complete error message.
- The smallest relevant code sample.
- The input that reproduces the issue.
