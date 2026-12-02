from collections import deque

quantity_food = int(input())
queue = deque(map(int, input().split()))

print(max(queue))

for _ in range(len(queue)):
    if quantity_food >= queue[0]:
        quantity_food -= queue[0]
        queue.popleft()
    else:
        print(f"Orders left: {' '.join(map(str, queue))}")
        break

    if not queue:
        print("Orders complete")