n = int(input())
commands = input().split()

matrix = []
miner_r, miner_c = 0, 0
total_coal = 0

for r in range(n):
    row = input().split()
    matrix.append(row)
    for c in range(n):
        if row[c] == "s":
            miner_r, miner_c = r, c
        elif row[c] == "c":
            total_coal += 1

directions = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1),
}

collected_coal = 0

for cmd in commands:
    dr, dc = directions[cmd]
    next_r, next_c = miner_r + dr, miner_c + dc

    if 0 <= next_r < n and 0 <= next_c < n:
        miner_r, miner_c = next_r, next_c
        cell = matrix[miner_r][miner_c]

        if cell == "c":
            collected_coal += 1
            matrix[miner_r][miner_c] = "*"
            if collected_coal == total_coal:
                print(f"You collected all coal! ({miner_r}, {miner_c})")
                break
        elif cell == "e":
            print(f"Game over! ({miner_r}, {miner_c})")
            break
else:
    remaining_coal = total_coal - collected_coal
    print(f"{remaining_coal} pieces of coal left. ({miner_r}, {miner_c})")