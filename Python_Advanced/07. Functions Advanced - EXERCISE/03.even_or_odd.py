def even_odd(*args):
    command = args[-1]
    numbers_to_filter = args[:-1]
    numbers = []
    if command == 'even':
        for number in numbers_to_filter:
            if number % 2 == 0:
                numbers.append(number)
    elif command == 'odd':
        for number in numbers_to_filter:
            if number % 2 != 0:
                numbers.append(number)
    return numbers

print(even_odd(1, 2, 3, 4, 5, 6, "even"))