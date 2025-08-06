def diagonal_sum(matrix):
    n = len(matrix)
    primary_sum = 0
    secondary_sum = 0

    for i in range(n):
        primary_sum += matrix[i][i]
        secondary_sum += matrix[i][n - 1 - i]

    return primary_sum, secondary_sum


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

p_sum, s_sum = diagonal_sum(matrix)
print("Primary diagonal sum:", p_sum)
print("Secondary diagonal sum:", s_sum)
