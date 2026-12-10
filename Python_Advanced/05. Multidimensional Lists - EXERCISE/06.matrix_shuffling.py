def is_valid_coordinates(r1, c1, r2, c2, rows, cols):
    return (
            0 <= r1 < rows and
            0 <= c1 < cols and
            0 <= r2 < rows and
            0 <= c2 < cols
    )


rows, cols = [int(x) for x in input().split()]
matrix = [input().split() for _ in range(rows)]

while True:
    command = input()
    if command == "END":
        break

    parts = command.split()

    if len(parts) != 5 or parts[0] != "swap":
        print("Invalid input!")
        continue

    try:
        r1, c1, r2, c2 = [int(x) for x in parts[1:]]
    except ValueError:
        print("Invalid input!")
        continue

    if is_valid_coordinates(r1, c1, r2, c2, rows, cols):
        matrix[r1][c1], matrix[r2][c2] = matrix[r2][c2], matrix[r1][c1]
        for row in matrix:
            print(*row)
    else:
        print("Invalid input!")