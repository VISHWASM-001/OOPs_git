class Student:
    college = "presidency"  # Class attribute


s1 = Student()
s1.name = "Ullas"
s2 = Student()
s2.name = "Rahul"
print(s1.college)
print(s2.college)



print(s1.__dict__)
print(s2.__dict__)