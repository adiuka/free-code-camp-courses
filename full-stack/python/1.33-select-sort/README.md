# Selection Sort

Repeatedly find the smallest element in the unsorted portion of the list and swap it with the first unsorted element.

## Solution

```python
def selection_sort(items):
    n = len(items)

    for i in range(n - 1):
        # Assume the first unsorted element is the smallest
        min_index = i

        # Find the smallest element in the unsorted portion
        for j in range(i + 1, n):
            if items[j] < items[min_index]:
                min_index = j

        # Only swap if the smallest element isn't already in place
        if min_index != i:
            items[i], items[min_index] = items[min_index], items[i]

    return items
```

## How It Works

1. Start at index `i = 0`.
2. Scan `items[i:]` to find the index of the smallest value.
3. Swap it into position `i` (skip the swap if it is already there).
4. Move to `i + 1` and repeat until the list is sorted.

## Complexity

| Case    | Time   | Space |
|---------|--------|-------|
| Best    | O(n²)  | O(1)  |
| Average | O(n²)  | O(1)  |
| Worst   | O(n²)  | O(1)  |

Sorting happens in place, so extra memory use is constant.

## User Stories Checklist

- Function is named `selection_sort` with one parameter
- Sorts in place, smallest to largest, and returns the same list
- Swaps the smallest unsorted element with the first unsorted element
- Skips unnecessary swaps (`if min_index != i`)
- No `sort()`, `sorted()`, imports, or add/remove list methods

## Variations

- **`min()` with a key:** shorter, but hides the inner loop.
- **`while` loops:** same logic with manual index handling.
- **Max-from-the-right:** still a valid selection sort, but it doesn't match the "swap the smallest" user story, so it may fail the tests.