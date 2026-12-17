def sum_negatives(*args):
    total_negatives = 0
    for number in args:
        if number < 0:
            total_negatives += number
    return total_negatives

def sum_positives(*args):
    total_positives = 0
    for number in args:
        if number > 0:
            total_positives += number
    return total_positives

def print_positive_or_negative(total_negatives, total_positives):
    if total_positives > abs(total_negatives):
        return "The positives are stronger than the negatives"
    else:
        return "The negatives are stronger than the positives"


sequence = list(map(int, input().split()))

total_negatives = sum_negatives(*sequence)
total_positives = sum_positives(*sequence)
print(total_negatives)
print(total_positives)
print(print_positive_or_negative(total_negatives, total_positives))