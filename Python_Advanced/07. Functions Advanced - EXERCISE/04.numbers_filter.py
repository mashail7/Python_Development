def even_odd_filter(**kwargs):
    result = {}
    for key, value in kwargs.items():
        if key == 'even':
            result["even"] = [number for number in value if number % 2 == 0]
        elif key == 'odd':
            result["odd"] = [number for number in value if number % 2 != 0]
    sorted_result = dict(sorted(result.items(), key=lambda x: -len(x[1])))
    return sorted_result

print(even_odd_filter(
odd=[1, 2, 3, 4, 10, 5],
even=[3, 4, 5, 7, 10, 2, 5, 5, 2],
))