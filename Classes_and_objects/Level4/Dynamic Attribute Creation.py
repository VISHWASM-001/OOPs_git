class Student:
    pass



s1 = Student()

s1.name = "Ullas"
s1.age = 21
print(s1.__dict__)  # Output: {'name': 'Ullas', 'age': 21}

s1.age = 22
s1.marks = 90
print(s1.__dict__)  # Output: {'name': 'Ullas', 'age': 22, 'marks': 90}