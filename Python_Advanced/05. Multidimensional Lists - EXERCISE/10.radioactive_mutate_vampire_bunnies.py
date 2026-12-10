def spread_bunnies(matrix, rows, cols):
    bunnies = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if matrix[r][c] == "B"
    ]

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for r, c in bunnies:
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                matrix[nr][nc] = "B"


rows, cols = [int(x) for x in input().split()]
matrix = []
player_r, player_c = 0, 0

for r in range(rows):
    row = list(input())
    matrix.append(row)
    if "P" in row:
        player_r, player_c = r, row.index("P")

commands = input()

moves = {
    "L": (0, -1),
    "R": (0, 1),
    "U": (-1, 0),
    "D": (1, 0),
}

won = False
dead = False

for cmd in commands:
    dr, dc = moves[cmd]
    next_r, next_c = player_r + dr, player_c + dc

    matrix[player_r][player_c] = "."

    if not (0 <= next_r < rows and 0 <= next_c < cols):
        won = True
    else:
        player_r, player_c = next_r, next_c
        if matrix[player_r][player_c] == "B":
            dead = True
        else:
            matrix[player_r][player_c] = "P"

    spread_bunnies(matrix, rows, cols)

    if not won and matrix[player_r][player_c] == "B":
        dead = True

    if won or dead:
        break

for row in matrix:
    print("".join(row))

if won:
    print(f"won: {player_r} {player_c}")
else:
    print(f"dead: {player_r} {player_c}")