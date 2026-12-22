# Shortest Path (Dijkstra's Algorithm)

`shortest_path` finds the shortest distance and route from a start node to the other nodes of a weighted graph stored as an adjacency matrix.

## Parameters

| Name | Description |
|---|---|
| `matrix` | Square matrix of edge weights; `INF` means no edge |
| `start_node` | Node to start from |
| `target_node` | Optional node to print; if `None`, all reachable nodes are printed |

## How it works

1. Set every distance to `INF`, except the start node (`0`).
2. Pick the unvisited node with the smallest distance and mark it visited.
3. For each unvisited neighbor, check whether going through this node is shorter. If so, update its distance and path.
4. Repeat until no reachable unvisited nodes remain.
5. Print the results and return `distances` and `paths`.

## Example

```python
distances, paths = shortest_path(adj_matrix, 0, 5)
```

Output:

```
0-5 distance: 6
Path: 0 -> 2 -> 1 -> 5
```

## Notes

- Edge weights must be non-negative.
- Time complexity is O(n²).
- The start node and unreachable nodes are not printed.
- An unreachable node has distance `INF`; ignore its entry in `paths`.