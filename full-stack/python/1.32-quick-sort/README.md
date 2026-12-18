# Quicksort in Python

A divide-and-conquer sorting algorithm. It picks a pivot, splits the list into smaller, equal, and larger elements, sorts the smaller and larger parts recursively, then joins everything together. This version returns a **new** list and never modifies the input.

## Code

```python
def quick_sort(items):
    if len(items) <= 1:
        return items[:]  # copy, so the input is never modified

    pivot = items[0]  # first element as pivot

    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]

    return quick_sort(less) + equal + quick_sort(greater)
```

## How it works

1. **Base case**: a list with 0 or 1 elements is already sorted, so return a copy of it.
2. **Choose a pivot**: here, the first element.
3. **Partition** into three sublists:
   - `less`: elements smaller than the pivot
   - `equal`: elements equal to the pivot
   - `greater`: elements larger than the pivot
4. **Recurse**: sort `less` and `greater`. `equal` needs no sorting, since all its values are identical.
5. **Concatenate**: `sorted(less) + equal + sorted(greater)`.

## Why concatenating works

After partitioning, the position of each group is already known:

- everything in `less` belongs to the left of the pivot value
- everything in `equal` is the pivot value, so it sits in the middle
- everything in `greater` belongs to the right

Elements from `less` never need to be compared with elements from `greater`, because the pivot already settled that. Once each side is sorted, joining them in order gives a fully sorted list.

## Why the recursion stops

The pivot and its duplicates always land in `equal`, so `less` and `greater` are each strictly shorter than the original list. Lists keep shrinking until they reach 0 or 1 elements, where the base case returns immediately.

## Trace: `[3, 6, 1, 5, 2]`

```
quick_sort([3, 6, 1, 5, 2])
  pivot = 3
  less = [1, 2], equal = [3], greater = [6, 5]

  quick_sort([1, 2])
    pivot = 1
    less = [], equal = [1], greater = [2]
    returns [] + [1] + [2] = [1, 2]

  quick_sort([6, 5])
    pivot = 6
    less = [5], equal = [6], greater = []
    returns [5] + [6] + [] = [5, 6]

  returns [1, 2] + [3] + [5, 6] = [1, 2, 3, 5, 6]
```

Read it bottom-up: the smallest calls finish first, and each call above stitches the sorted pieces together. The actual sorting happens during the concatenation step.

## Duplicates example

`quick_sort([4, 2, 4, 1])`:

- pivot = `4`
- `less = [2, 1]`, `equal = [4, 4]`, `greater = []`
- result: `[1, 2] + [4, 4] + []` = `[1, 2, 4, 4]`

## Complexity

| Case    | Time       | Space  |
|---------|------------|--------|
| Best    | O(n log n) | O(n)   |
| Average | O(n log n) | O(n)   |
| Worst   | O(n²)      | O(n)   |

The worst case happens when the pivot is repeatedly the smallest or largest element, for example with the first element as pivot on an already sorted list. Space is O(n) at each level because this version builds new lists instead of sorting in place.