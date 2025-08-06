def identity_matrix(n):
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(1)
            else:
                row.append(0)
        matrix.append(row)
    return matrix

n = int(input("Enter size of matrix: "))
result = identity_matrix(n)

print("Identity Matrix:")
for row in result:
    print(row)
