rows = int(input())

matrix = []
for row in range(rows):
    data = [int(el) for el in input().split(", ")]
    matrix.append(data)

flattened_matrix = [num for row in matrix for num in row]
print(flattened_matrix)