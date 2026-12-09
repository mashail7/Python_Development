rows, cols = [int(el) for el in input().split()]
matrix = []

for row in range(ord("a"), rows + ord("a")):
    current_row = []
    for col in range(cols):
        palindrome = chr(row) + chr(row + col) +  chr(row)
        current_row.append(palindrome)
    matrix.append(current_row)

for row in matrix:
    print(*row)