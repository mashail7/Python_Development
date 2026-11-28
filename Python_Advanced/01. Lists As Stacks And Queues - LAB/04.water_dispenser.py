from collections import deque
queue = deque()
water = int(input())

while True:
    input_string = input()
    if input_string == 'Start':
        while True:
            command = input()
            if command == 'End':
                break
            elif command.startswith('refill'):
                water += int(command.split(' ')[1])
            else:
                if int(command) > water:
                    print(f"{queue.popleft()} must wait")
                else:
                    print(f"{queue.popleft()} got water")
                    water -= int(command)
        break

    queue.append(input_string)

print(f"{water} liters left")