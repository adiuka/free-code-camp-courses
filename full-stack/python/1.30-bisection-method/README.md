# Binary Search and the Bisection Method

Both halve a search range until they can stop.

## 1. Binary search on a list

```python
def binary_search(search_list, value):
    path_to_target = []
    low = 0
    high = len(search_list) - 1

    while low <= high:
        mid = (low + high) // 2
        value_at_middle = search_list[mid]
        path_to_target.append(value_at_middle)

        if value == value_at_middle:
            return path_to_target, f'Value found at index {mid}'
        elif value > value_at_middle:
            low = mid + 1
        else:
            high = mid - 1

    return [], "Value not found"
```

- The list must be sorted.
- `mid` is the index; `value_at_middle` is the element there.

## 2. Square root by bisection

```python
def square_root_bisection(square_target, tolerance=1e-7, max_iterations=100):
    if square_target < 0:
        raise ValueError('Square root of negative number is not defined in real numbers')

    if square_target == 0 or square_target == 1:
        print(f'The square root of {square_target} is {square_target}')
        return square_target

    low = 0
    high = max(1, square_target)

    for _ in range(max_iterations):
        mid = (low + high) / 2

        if mid ** 2 < square_target:
            low = mid
        else:
            high = mid

        if high - low <= tolerance:
            root = (low + high) / 2
            print(f'The square root of {square_target} is approximately {root}')
            return root

    print(f'Failed to converge within {max_iterations} iterations')
    return None
```

- **Idea:** guess the middle, square it, keep the half that contains the answer.
- **Tolerance:** how narrow the range must be before you stop. `1e-7` means `0.0000001`.
- **Max iterations:** when to give up.
- **`max(1, square_target)`:** roots of numbers between 0 and 1 are bigger than the number, so the upper bound must be at least 1. It runs once, before the loop.