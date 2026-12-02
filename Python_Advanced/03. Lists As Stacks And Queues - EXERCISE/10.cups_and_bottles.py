from collections import deque

cups = deque(map(int, input().split()))
bottles = list(map(int, input().split()))

wasted_water = 0

while cups and bottles:
    current_bottle = bottles.pop()
    cups[0] -= current_bottle

    if cups[0] <= 0:
        wasted_water += abs(cups.popleft())

if not cups:
    print(f"Bottles: {' '.join(map(str, reversed(bottles)))}")
else:
    print(f"Cups: {' '.join(map(str, cups))}")

print(f"Wasted litters of water: {wasted_water}")