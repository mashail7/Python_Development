from collections import deque

rows, cols = [int(x) for x in input().split()]
snake = deque(input())

for row in range(rows):
    current_row = deque()
    for _ in range(cols):
        char = snake.popleft()
        snake.append(char)

        if row % 2 == 0:
            current_row.append(char)
        else:
            current_row.appendleft(char)

    print("".join(current_row))