class Employee:
    def __init__(self,name,salary,Department):
        self.name = name
        self.salary = salary
        self.Department = Department
    def display(self):
        print(f"{self.name},{self.salary},{self.Department}")    

E1 = Employee("vishwas",50000,"IT")       
E1.display() 