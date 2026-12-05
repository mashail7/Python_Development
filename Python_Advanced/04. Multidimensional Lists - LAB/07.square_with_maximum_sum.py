import sys

n_rows, n_cols = [int(el) for el in input().split(", ")]

matrix = []
for _ in range(n_rows):
    data = [int(el) for el in input().split(", ")]
    matrix.append(data)

biggest_sum = -sys.maxsize
smaller_matrix = []

for row in range(n_rows - 1):
    for col in range(n_cols - 1):
        current_number = matrix[row][col]
        next_number = matrix[row][col + 1]
        under_number = matrix[row + 1][col]
        diagonal_number = matrix[row + 1][col + 1]
        sum = current_number + next_number + under_number + diagonal_number
        if sum > biggest_sum:
            biggest_sum = sum
            smaller_matrix = [current_number, next_number], [under_number, diagonal_number]

print(*smaller_matrix[0])
print(*smaller_matrix[1])
print(biggest_sum)