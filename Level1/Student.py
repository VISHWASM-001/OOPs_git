class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Course: {self.course}"




s1 = Student("Ullas", 21, "Computer Science")       
info_ullas = s1.get_details()
print(info_ullas)  # Output: Name: Ullas, Age: 21, Course: Computer Science