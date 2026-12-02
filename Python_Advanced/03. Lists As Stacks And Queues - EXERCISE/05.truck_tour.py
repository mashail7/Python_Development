from collections import deque

n_petrol_pumps = int(input())
pumps = deque()

for _ in range(n_petrol_pumps):
    petrol, distance = map(int, input().split())
    pumps.append((petrol, distance))

start_index = 0
stops = 0

while stops < n_petrol_pumps:
    fuel = 0
    for petrol, distance in pumps:
        fuel += petrol
        if fuel < distance:
            pumps.rotate(-1)
            start_index += 1
            stops = 0
            break
        fuel -= distance
        stops += 1

print(start_index)