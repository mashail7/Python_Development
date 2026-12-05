n_rows, n_cols = [int(el) for el in input().split(", ")]

matrix = []
matrix_sum = 0
for _ in range(n_rows):
    data = ([int(el) for el in input().split(", ")])
    matrix.append(data)
    matrix_sum += sum(data)

print(matrix_sum)
print(matrix)