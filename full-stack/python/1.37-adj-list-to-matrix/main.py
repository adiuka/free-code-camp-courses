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