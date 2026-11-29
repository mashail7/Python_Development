n = int(input())
reservations = set()

for _ in range(n):
    code = input()
    reservations.add(code)

while True:
    guest = input()
    if guest == "END":
        break
    elif guest in reservations:
        reservations.remove(guest)

print(len(reservations))
sorted_reservations = sorted(reservations)

for reservation in sorted_reservations:
    print(reservation)