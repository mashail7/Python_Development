def math_operations(*args, **kwargs):
    for i in range(len(args)):
        num = args[i]
        step = i % 4

        if step == 0:
            kwargs["a"] += num
        elif step == 1:
            kwargs["s"] -= num
        elif step == 2:
            if num == 0:
                continue
            kwargs["d"] /= num
        elif step == 3:
            kwargs["m"] *= num

    sorted_list = sorted(kwargs.items(), key=lambda x: (-x[1], x[0]))
    return "\n".join(f"{key}: {value:.1f}" for key, value in sorted_list)

print(math_operations(2.1, 12.56, 0.0, -3.899, 6.0, -20.65, a=1, s=7,
d=33, m=15))