def sparse_matrix(matrix):
    sparse = []
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] != 0:
                sparse.append((i, j, matrix[i][j]))
    return sparse

matrix = [
    [0, 0, 3],
    [0, 4, 0],
    [5, 0, 0]
]

sparse = sparse_matrix(matrix)

print("Sparse Matrix Representation (row, col, value):")
for row in sparse:
    print(row)
