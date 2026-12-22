# Fibonacci

A small Python function that returns the nth Fibonacci number.

## Overview

Each number in the Fibonacci sequence is the sum of the two before it:

| n    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7  |
|------|---|---|---|---|---|---|---|----|
| F(n) | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 |

Indexing starts at 0.

## Code

```python
def fibonacci(n):
    sequence = [0, 1]
    
    for i in range(2, n + 1):
        sequence.append(sequence[i - 2] + sequence[i - 1])

    return sequence[n]

print(fibonacci(3))
```

## Requirements

Python 3. No external libraries are needed.

## Usage

Save the code as `fibonacci.py`, then run:

```bash
python fibonacci.py
```

Output:

```
2
```

On some systems the command is `python3`.

## Function reference

### `fibonacci(n)`

| Item      | Description                                   |
|-----------|-----------------------------------------------|
| Parameter | `n` (int): a non-negative position in the sequence |
| Returns   | int: the Fibonacci number at position `n`     |

## How it works

1. Start a list with the first two values, `[0, 1]`.
2. For each position from 2 to `n`, append the sum of the previous two values.
3. Return the value at index `n`.

For `n = 0` or `n = 1`, the loop doesn't run and the starting value is returned.

## Complexity

- **Time:** O(n) additions
- **Space:** O(n) list entries

Fibonacci numbers grow quickly, so for large `n` the additions and memory use become more expensive than these counts suggest.

## Limitations

The input isn't validated:

- `n = -1` returns `1` and `n = -2` returns `0`, because Python reads negative indices from the end of the list.
- `n <= -3` raises an `IndexError`.
- A non-integer such as `3.5` raises a `TypeError`.