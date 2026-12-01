class Student:

    def calculate(self, maths , science, english):
        self.total = maths + science + english
        self.percentage = (self.total / 300) * 100

    def display(self):
        print(f"Total Marks: {self.total}, Percentage: {self.percentage}%") 


s1 = Student()
s1.name = "Ullas"
s1.calculate(90, 85, 95)
s1.display()


s2 = Student()
s2.name = "Rahul"
s2.calculate(80, 75, 82)
s2.display()



