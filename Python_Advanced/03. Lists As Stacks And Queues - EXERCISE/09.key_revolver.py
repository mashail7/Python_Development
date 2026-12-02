from collections import deque

bullet_price = int(input())
barrel_size = int(input())
bullets = list(map(int, input().split()))
locks = deque(map(int, input().split()))
intelligence_value = int(input())

shots_in_barrel = 0
total_bullets_fired = 0

while bullets and locks:
    current_bullet = bullets.pop()
    shots_in_barrel += 1
    total_bullets_fired += 1

    if current_bullet <= locks[0]:
        print("Bang!")
        locks.popleft()
    else:
        print("Ping!")

    if shots_in_barrel == barrel_size and bullets:
        print("Reloading!")
        shots_in_barrel = 0

if not locks:
    money_earned = intelligence_value - (total_bullets_fired * bullet_price)
    print(f"{len(bullets)} bullets left. Earned ${money_earned}")
else:
    print(f"Couldn't get through. Locks left: {len(locks)}")