class Employee:
    pass

e1 = Employee()
e1.name ="vishwas"
e1.salary = 50000
e1.age = 22

print(e1.__dict__)  # Output: {'name': 'vishwas', 'salary': 50000, 'age': 22}