rows = int(input())

matrix = []
for row in range(rows):
    data = [int(el) for el in input().split(", ")]
    matrix.append(data)

primary_diagonal = []
secondary_diagonal = []
sum_primary = 0
sum_secondary = 0

for i in range(rows):
    primary_diagonal.append(matrix[i][i])
    sum_primary += matrix[i][i]
    secondary_diagonal.append(matrix[i][-1 - i])
    sum_secondary += matrix[i][-1 - i]

print(f"Primary diagonal: {', '.join(str(el) for el in primary_diagonal)}. Sum: {sum_primary}")
print(f"Secondary diagonal: {', '.join(str(el) for el in secondary_diagonal)}. Sum: {sum_secondary}")