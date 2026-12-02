parentheses = input()

opening_brackets = '{(['
closing_brackets = '})]'
balanced_brackets = '{}()[]'

is_balanced = True
opening_brackets_stack = []

for char in parentheses:
    if char in opening_brackets:
        opening_brackets_stack.append(char)
    elif char in closing_brackets and opening_brackets_stack:
        new_parentheses = opening_brackets_stack.pop() + char
        if new_parentheses not in balanced_brackets:
            is_balanced = False
            break
    else:
        is_balanced = False
        break

if is_balanced:
    print("YES")
else:
    print("NO")