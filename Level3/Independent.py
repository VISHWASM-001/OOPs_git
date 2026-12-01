class Independent:
    def __init__(self, name):
        self.name = name

s1 = Independent("Ullas")
print(s1.name)  # Output: Ullas
s2 = Independent("Ullas")
print(s2.name)  # Output: Ullas

print(s1 is s2)  # Output: False

print(id(s1))  # Output: Memory address of s1
print(id(s2))  # Output: Memory address of s2 (different from s1)