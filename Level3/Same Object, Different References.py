class Student:
    pass



s1 = Student()
s1.name = "Ullas"
s2 = s1

print(s1.name)  # Output: Ullas
print(s2.name)  # Output: Ullas


print(s1 is s2)  # Output: True
print(s1 == s2)  # Output: True
print(id(s1))  # Output: Memory address of s1
print(id(s2))  # Output: Memory address of s2 (same as s1
