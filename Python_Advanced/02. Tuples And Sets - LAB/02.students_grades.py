n = int(input())
students = {}

for _ in range(n):
    student_and_grade = tuple(input().split())
    student = student_and_grade[0]
    grade = float(student_and_grade[1])

    if student not in students:
        students[student] = []
    students[student].append(grade)

for key, values in students.items():
    average_grade = sum(values) / len(values)
    print(f"{key} -> {' '.join([f'{el:.2f}' for el in values])} (avg: {average_grade:.2f})")