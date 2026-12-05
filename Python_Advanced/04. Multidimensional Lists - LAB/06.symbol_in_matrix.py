n = int(input())

matrix = []
for _ in range(n):
    data = list(input())
    matrix.append(data)

symbol_to_search = input()
symbol_index = None
is_found = False

for row_index in range(n):
    for column_index in range(n):
        if symbol_to_search == matrix[row_index][column_index]:
            symbol_index = (row_index, column_index)
            is_found = True
            break
    if is_found:
        break

if is_found:
    print(symbol_index)
else:
    print(f"{symbol_to_search} does not occur in the matrix")