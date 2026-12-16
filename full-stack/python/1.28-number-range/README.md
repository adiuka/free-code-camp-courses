# Why the recursive list comes out reversed

## The code

```python
def range_of_numbers(start_num, end_num):
    if start_num > end_num:
        return []

    number_range = range_of_numbers(start_num + 1, end_num)
    number_range.append(start_num)
    return number_range

print(range_of_numbers(2, 5))  # [5, 4, 3, 2]
```

## Why

Each call waits for the recursive call to return **before** appending. The deepest call therefore appends first, and `append` always adds to the end.

| Order of return | Appends | List so far    |
|-----------------|---------|----------------|
| 1st             | 5       | `[5]`          |
| 2nd             | 4       | `[5, 4]`       |
| 3rd             | 3       | `[5, 4, 3]`    |
| 4th             | 2       | `[5, 4, 3, 2]` |

## Fix

Recurse on `end_num` so the largest number is appended last:

```python
def range_of_numbers(start_num, end_num):
    if start_num > end_num:
        return []

    number_range = range_of_numbers(start_num, end_num - 1)
    number_range.append(end_num)
    return number_range

print(range_of_numbers(2, 5))  # [2, 3, 4, 5]
```

## Takeaway

Code **before** the recursive call runs on the way down. Code **after** it runs on the way back up, in reverse order.