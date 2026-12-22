# Depth-First Search (DFS)

**Task:** given an undirected graph (as an adjacency matrix) and a start node, return a list of all nodes reachable from that node, including the start.

In the matrix, a `1` at row `i`, column `j` means nodes `i` and `j` are connected.

## Code

```python
def dfs(adj_matrix, start):
    visited = []          # result: nodes in visit order
    seen = set()          # fast "already visited?" check
    stack = [start]       # nodes waiting to be visited

    while stack:          # while any are waiting
        node = stack.pop()    # newest first = depth-first
        if node in seen:      # skip duplicates
            continue
        seen.add(node)
        visited.append(node)

        # walk the node's row: index = neighbor, value = 0 or 1
        for neighbor, connected in enumerate(adj_matrix[node]):
            if connected and neighbor not in seen:
                stack.append(neighbor)

    return visited
```

## Example

```python
matrix = [[0, 1, 0],
          [1, 0, 0],
          [0, 0, 0]]

dfs(matrix, 0)  # [0, 1]
dfs(matrix, 2)  # [2]
```