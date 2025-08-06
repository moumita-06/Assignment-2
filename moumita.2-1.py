def count_zeros(matrix):
    count = 0
    for row in matrix:
        for val in row:
            if val == 0:
                count += 1
    return count

matrix = [
    [1, 0, 3],
    [4, 5, 0],
    [0, 7, 8]
]

print("Number of zeros:", count_zeros(matrix))
