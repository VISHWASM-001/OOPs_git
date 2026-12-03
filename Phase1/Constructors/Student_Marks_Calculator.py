class Student:
    def __init__(self, name, *args):
        self.name = name
        self.marks = args
        self.calculate()

    def calculate(self):
        self.sum = sum(self.marks)
        self.average = self.sum / len(self.marks)
        self.highest = max(self.marks)
        self.lowest = min(self.marks)

    def display(self):
        print("Total:", self.sum)
        print("Average:", self.average)
        print("Highest:", self.highest)
        print("Lowest:", self.lowest)


s1 = Student("vishwas", 100, 90, 88)
s1.display()