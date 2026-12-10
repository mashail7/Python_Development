n = int(input())
matrix = [[int(x) for x in input().split()] for _ in range(n)]
bombs = [[int(x) for x in coord.split(",")] for coord in input().split()]

for r, c in bombs:
    bomb_value = matrix[r][c]

    if bomb_value <= 0:
        continue

    for row in range(r - 1, r + 2):
        for col in range(c - 1, c + 2):
            if 0 <= row < n and 0 <= col < n:
                if matrix[row][col] > 0:
                    matrix[row][col] -= bomb_value

alive_cells = [num for row in matrix for num in row if num > 0]

print(f"Alive cells: {len(alive_cells)}")
print(f"Sum: {sum(alive_cells)}")
for row in matrix:
    print(*row)