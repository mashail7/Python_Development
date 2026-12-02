from collections import deque

green_light = int(input())
free_window = int(input())

cars = deque()
passed_cars = 0
crashed = False

while True:
    command = input()
    if command == "END":
        break

    if command == "green":
        current_green = green_light

        while current_green > 0 and cars:
            car = cars.popleft()
            time_available = current_green + free_window

            if len(car) <= current_green:
                current_green -= len(car)
                passed_cars += 1
            elif len(car) <= time_available:
                current_green = 0
                passed_cars += 1
            else:
                character_hit = car[time_available]
                print("A crash happened!")
                print(f"{car} was hit at {character_hit}.")
                crashed = True
                break

        if crashed:
            break
    else:
        cars.append(command)

if not crashed:
    print("Everyone is safe.")
    print(f"{passed_cars} total cars passed the crossroads.")