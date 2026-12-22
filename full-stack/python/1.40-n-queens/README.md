# N-Queens

## Problem
Place `n` queens on an `n×n` board so that no two share a row, column or diagonal.

A solution is a list where the **index is the row** and the **value is the column**. `[1, 3, 0, 2]` means:

```
. Q . .
. . . Q
Q . . .
. . Q .
```

## Requirements
- Function `solve_n_queens(n)` with exactly one argument
- Return `[]` if `n < 1`
- Return a list of all solutions

## Solution

```python
def solve_n_queens(n):
    if n < 1:
        return []

    solutions = []

    def is_safe(placement, col):
        row = len(placement)
        for r, c in enumerate(placement):
            if c == col or row - r == abs(col - c):
                return False
        return True

    def place(placement):
        if len(placement) == n:
            solutions.append(placement.copy())
            return

        for col in range(n):
            if is_safe(placement, col):
                placement.append(col)
                place(placement)
                placement.pop()

    place([])
    return solutions
```

## Key ideas
- **Backtracking:** place a queen (`append`), search the next row (`place`), then undo it (`pop`).
- **Rows:** there is one queen per row, so `len(placement)` is the next row.
- **Columns:** `c == col` detects a shared column.
- **Diagonals:** two queens share one when the row distance equals the column distance.
- **`copy()`:** saves a snapshot, because `placement` keeps changing.
- **`place([])`:** starts the recursion with an empty board.
- **Inner functions:** they can use `n` and `solutions` without extra arguments.

## Examples

| `n` | Number of solutions |
|-----|---------------------|
| 1 | 1 |
| 2 | 0 |
| 3 | 0 |
| 4 | 2 |
| 6 | 4 |
| 8 | 92 |