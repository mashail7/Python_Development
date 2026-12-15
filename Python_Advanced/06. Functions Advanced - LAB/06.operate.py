from functools import reduce
def sum_nums(*args):
    return reduce(lambda x, y: x + y, args)

def sub_nums(*args):
    return reduce(lambda x, y: x - y, args)

def mul_nums(*args):
    return reduce(lambda x, y: x * y, args)

def div_nums(*args):
    return reduce(lambda x, y: x / y, args)

mapper = {
    "+": sum_nums,
    "-": sub_nums,
    "*": mul_nums,
    "/": div_nums,
}

def operate(operator, *args):
    func = mapper[operator]
    return func(*args)

print(operate("+", 1, 2, 3))