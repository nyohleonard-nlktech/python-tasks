# Unit 07 – Algorithms and Problem Solving

**Goal:** Describe a solution as steps, implement it, and reason about its behaviour.

## Examples

| File | Algorithm or technique |
|---|---|
| `linear_search.py` | Iterative and recursive linear search |
| `climbing_stairs.py` | Recursion with memoisation |
| `character_frequency.py` | Frequency counting with a dictionary |

## Linear search

Linear search checks values one by one until it finds the target or reaches the end. If a list has `n` items, the worst case examines all `n` items: O(n).

## Recursion

A recursive function calls itself with a smaller problem. It needs a base case that stops the calls. Without a reachable base case, Python eventually raises a recursion-related error.

The climbing-stairs example uses memoisation: previously computed results are stored so the same subproblem is not repeatedly calculated.

## Practice

1. Count how many times a target appears in a list.
2. Implement binary search after sorting a list. Explain why the input must be sorted.
3. Compare iterative and recursive linear search.
4. Draw a call tree for a small climbing-stairs input.
5. State the best and worst cases for your algorithm.
