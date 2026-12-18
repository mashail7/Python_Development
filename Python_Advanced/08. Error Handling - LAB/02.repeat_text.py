text = input()
try:
    integer = int(input())
except ValueError:
    print("Variable times must be an integer")
else:
    print(text * integer)