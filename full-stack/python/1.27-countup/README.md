# The `countup` Recursive Function

```python
def countup(number):
    if number < 1:
        return []
    count_list = countup(number - 1)
    count_list.append(number)
    return count_list

print(countup(5))  # [1, 2, 3, 4, 5]
```

## What it does

`countup(n)` returns a list of the integers from 1 to `n`. If `n` is less than 1, it returns an empty list.

## How it works

- **Base case:** when `number < 1`, the function returns `[]`. This stops the recursion.
- **Recursive case:** it calls `countup(number - 1)` to build the list up to the previous number, then appends `number` to it.

## Trace of `countup(3)`

The calls go down until they reach the base case:

```
countup(3)
  countup(2)
    countup(1)
      countup(0)  -> []
```

The list is then built as the calls return:

| Call | Receives | Returns |
|---|---|---|
| `countup(0)` | nothing (base case) | `[]` |
| `countup(1)` | `[]` | `[1]` |
| `countup(2)` | `[1]` | `[1, 2]` |
| `countup(3)` | `[1, 2]` | `[1, 2, 3]` |

The numbers come out in ascending order because `append` runs **after** the recursive call.

## Complexity

- **Time:** O(n), with one call and one append (amortized O(1)) per number.
- **Space:** O(n), for the call stack and the list.

## Limitations

Python's default recursion limit is about 1000, so a large input such as `countup(10000)` raises `RecursionError`. For large values, use `list(range(1, number + 1))`.