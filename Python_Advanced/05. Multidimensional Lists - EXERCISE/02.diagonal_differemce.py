rows = int(input())
matrix = [[int(el) for el in input().split()] for _ in range(rows)]

primary_diagonal = [matrix[i][i] for i in range(rows)]
secondary_diagonal = [matrix[i][-1 - i] for i in range(rows)]

print(abs(sum(primary_diagonal) - sum(secondary_diagonal)))