# Merge Sort in Python

A divide-and-conquer sorting algorithm. It splits the array in half, recursively sorts each half, then merges the two sorted halves back together. This version sorts the array **in place**.

## How it works

1. **Divide**: split the array at the midpoint.
2. **Conquer**: recursively sort the left and right halves.
3. **Merge**: compare the front elements of both halves, copying the smaller one back into the original array. Then copy over any leftovers.

## Code

```python
def merge_sort(array):
    if len(array) <= 1:
        return

    middle_point = len(array) // 2
    left_part = array[:middle_point]
    right_part = array[middle_point:]

    merge_sort(left_part)
    merge_sort(right_part)

    left_array_index = 0
    right_array_index = 0
    sorted_index = 0

    while left_array_index < len(left_part) and right_array_index < len(right_part):
        if left_part[left_array_index] < right_part[right_array_index]:
            array[sorted_index] = left_part[left_array_index]
            left_array_index += 1
        else:
            array[sorted_index] = right_part[right_array_index]
            right_array_index += 1
        sorted_index += 1

    while left_array_index < len(left_part):
        array[sorted_index] = left_part[left_array_index]
        left_array_index += 1
        sorted_index += 1

    while right_array_index < len(right_part):
        array[sorted_index] = right_part[right_array_index]
        right_array_index += 1
        sorted_index += 1


if __name__ == '__main__':
    numbers = [4, 10, 6, 14, 2, 1, 8, 5]
    print('Unsorted array: ')
    print(numbers)
    merge_sort(numbers)
    print('Sorted array: ')
    print(numbers)
```

## Example output

```
Unsorted array:
[4, 10, 6, 14, 2, 1, 8, 5]
Sorted array:
[1, 2, 4, 5, 6, 8, 10, 14]
```

## Complexity

| Case    | Time       | Space |
|---------|------------|-------|
| Best    | O(n log n) | O(n)  |
| Average | O(n log n) | O(n)  |
| Worst   | O(n log n) | O(n)  |

## Notes

- Not stable as written: the `<` comparison takes from the right half on ties. Using `<=` would make it stable.
- Guaranteed O(n log n), but needs extra memory for the temporary halves.