# Binary Search with Path Tracking

`binary_search(search_list, value)` looks for `value` in a **sorted** list and records each element it checks.

## How it works

1. Set `low` and `high` to the first and last indices.
2. Check the middle element and append it to `path_to_target`.
3. If it matches, return. If `value` is larger, search the right half; otherwise search the left half.
4. Repeat until found or until `low > high`.

## Return value

A tuple of `(path, message)`:

- Found: the elements checked, and `"Value found at index N"`
- Not found: an empty list, and `"Value not found"`

## Examples

| List | Target | Result |
|---|---|---|
| `[1, 2, 3, 4, 5]` | 3 | `([3], 'Value found at index 2')` |
| `[1, 2, 3, 4, 5, 9]` | 4 | `([3, 5, 4], 'Value found at index 3')` |
| `[1, 3, 5, 9, 14, 22]` | 10 | `([], 'Value not found')` |

In the last example, 5, 14 and 9 are checked, but the function returns an empty list because 10 isn't there.

## Complexity

- Time: O(log n), since each step halves the search range.
- Space: O(log n) for the path list.