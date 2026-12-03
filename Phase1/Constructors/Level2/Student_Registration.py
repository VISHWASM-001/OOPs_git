class Student:

    def __init__(self, name, age, course, city):
        self.name = name
        self.age = age
        self.course = course
        self.city = city

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("City:", self.city)


s1 = Student(city="Bengaluru", course="Python", age=22, name="Rahul")

s1.display()