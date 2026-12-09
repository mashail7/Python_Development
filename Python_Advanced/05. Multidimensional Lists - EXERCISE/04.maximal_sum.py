rows, cols = map(int, input().split())
matrix = [[int(el) for el in input().split()] for _ in range(rows)]

maximal_sum = float("-inf")
submatrix = []
for row in range(rows - 2):
    for col in range(cols - 2):
        current_sum = sum(
            sum(matrix[r][col: col + 3])
            for r in range(row, row + 3)
        )
        if current_sum > maximal_sum:
            maximal_sum = current_sum
            submatrix = [[matrix[row][col], matrix[row][col + 1], matrix[row][col + 2]],
                         [matrix[row + 1][col], matrix[row + 1][col + 1], matrix[row + 1][col + 2]],
                         [matrix[row + 2][col], matrix[row + 2][col + 1], matrix[row + 2][col + 2]]]
print(f"Sum = {maximal_sum}")
for row in submatrix:
    print(*row)