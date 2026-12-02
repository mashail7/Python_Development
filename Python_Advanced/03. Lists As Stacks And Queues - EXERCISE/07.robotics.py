from collections import deque

robots_data = input().split(";")
robots = []

for item in robots_data:
    name, proc_time = item.split("-")
    robots.append({
        "name": name,
        "process_time": int(proc_time),
        "free_at": 0
    })

hours, minutes, seconds = map(int, input().split(":"))
current_time = hours * 3600 + minutes * 60 + seconds

products = deque()
while True:
    line = input()
    if line == "End":
        break
    products.append(line)

while products:
    current_time += 1
    product = products.popleft()
    assigned = False

    for robot in robots:
        if current_time >= robot["free_at"]:
            robot["free_at"] = current_time + robot["process_time"]

            total_sec = current_time % 86400
            h = total_sec // 3600
            m = (total_sec % 3600) // 60
            s = total_sec % 60

            print(f"{robot['name']} - {product} [{h:02d}:{m:02d}:{s:02d}]")
            assigned = True
            break

    if not assigned:
        products.append(product)