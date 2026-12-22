# Adjacency List to Matrix

Converts a graph's adjacency list into an adjacency matrix. Nodes must be numbered `0` to `n-1`.

## Code

```python
def adjacency_list_to_matrix(adj_list):
    n = len(adj_list)
    matrix = []
    for row in range(n):
        matrix_row = []
        for element in range(n):
            matrix_row.append(0)
        matrix.append(matrix_row)

    for node, neighbors in adj_list.items():
        for neighbor in neighbors:
            matrix[node][neighbor] = 1

    for row in matrix:
        print(row)

    return matrix

print(adjacency_list_to_matrix({0: [2], 1: [2, 3], 2: [0, 1, 3], 3: [1, 2]}))
```

## How it works

1. Build an `n × n` matrix filled with zeros.
2. Set `matrix[node][neighbor] = 1` for each edge.
3. Print each row, then return the matrix.

## Output

```
[0, 0, 1, 0]
[0, 0, 1, 1]
[1, 1, 0, 1]
[0, 1, 1, 0]
[[0, 0, 1, 0], [0, 0, 1, 1], [1, 1, 0, 1], [0, 1, 1, 0]]
```

The last line comes from the outer `print`, which prints the returned matrix.