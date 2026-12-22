def dfs(adj_matrix, start):
    visited = []
    seen = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)

        visited.append(node)

        for neighbor, connected in enumerate(adj_matrix[node]):
            if connected and neighbor not in seen:
                stack.append(neighbor)

    return visited