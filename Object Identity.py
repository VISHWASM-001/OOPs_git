class Student:
    pass


s1 = Student()
s2 = s1
s3 = Student()

print(s1 is s2)
print(s1 == s3)

print(id(s1))
print(id(s2))
print(id(s3))