"""
LINEAR SEARCH IN PYTHON
Includes:
1. Iterative Linear Search
2. Recursive Linear Search
3. Test cases covering all edge cases
"""

# -------------------------------
# Iterative Linear Search
# -------------------------------
def linear_search_iterative(arr, target):
    """
    Searches for target in arr using iteration.

    Parameters:
        arr (list): List of elements
        target: Value to search for

    Returns:
        int: Index of first occurrence of target, or -1 if not found
    """
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# -------------------------------
# Recursive Linear Search
# -------------------------------
def linear_search_recursive(arr, target, index=0):
    """
    Searches for target in arr using recursion.

    Parameters:
        arr (list): List of elements
        target: Value to search for
        index (int): Current index (used internally)

    Returns:
        int: Index of first occurrence of target, or -1 if not found
    """
    # Base case: array exhausted
    if index == len(arr):
        return -1

    # Base case: target found
    if arr[index] == target:
        return index

    # Recursive call
    return linear_search_recursive(arr, target, index + 1)


# -------------------------------
# Main Program (Testing)
# -------------------------------
if __name__ == "__main__":

    test_cases = [
        ([], 5, "Empty array"),
        ([10, 20, 30], 10, "Target at first position"),
        ([10, 20, 30], 30, "Target at last position"),
        ([5, 7, 7, 9], 7, "Multiple occurrences (first occurrence)"),
        ([1, 2, 3], 8, "Target not present"),
    ]

    for arr, target, description in test_cases:
        print(f"\nTest case: {description}")
        print("Array:", arr)
        print("Target:", target)

        idx_iter = linear_search_iterative(arr, target)
        idx_rec = linear_search_recursive(arr, target)

        print("Iterative result:", idx_iter)
        print("Recursive result:", idx_rec)
