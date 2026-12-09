n_rows, n_cols = map(int, input().split())
matrix = []
count = 0

for i in range(n_rows):
    data = [el for el in input().split()]
    matrix.append(data)

for row in range(n_rows - 1):
    for col in range(n_cols - 1):
        if (matrix[row][col] == matrix[row][col + 1] and matrix[row][col] == matrix[row + 1][col]
                and matrix[row][col] == matrix[row + 1][col + 1]):
            count += 1
print(count)