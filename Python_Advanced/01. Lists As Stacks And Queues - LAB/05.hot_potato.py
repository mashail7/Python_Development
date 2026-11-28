from collections import deque
queue = deque(input().split())
rotations = int(input()) - 1

while len(queue) > 1:
    queue.rotate(-rotations)
    print(f"Removed {queue.popleft()}")

print(f"Last is {queue[0]}")