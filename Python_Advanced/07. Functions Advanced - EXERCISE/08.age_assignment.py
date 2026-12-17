def age_assignment(*args, **kwargs):
    people = {}
    for name in args:
        for letter, age in kwargs.items():
            if letter == name[0]:
                people[name] = age
    sorted_people = sorted(people.items(), key=lambda x: x[0])
    return "\n".join(f"{name} is {age} years old." for name, age in sorted_people)

print(age_assignment("Peter", "George", G=26, P=19))