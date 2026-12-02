box = list(map(int, input().split()))
one_rack_capacity = int(input())
sum = 0
racks = 1

while box:
    if sum + box[-1] < one_rack_capacity:
        sum += box[-1]
        box.pop()
    elif sum + box[-1] == one_rack_capacity:
        sum = 0
        box.pop()
        if box:
            racks += 1
    else:
        sum = 0
        racks += 1

print(racks)