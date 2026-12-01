class Student:
    def display(self):
        print(self.name, self.age)



s1 = Student()
s1.name = "Ullas"
s1.age = 21

s2 = Student()
s2.name = "Arjun"   
s2.age = 22



s2.display()  # Output: Arjun 22
s1.display()  # Output: Ullas 21