class Employee:
    name = "Arjun"
    salary = 50000
    department = "IT"

    def display(self):
        return f"Name: {self.name}, Salary: {self.salary}, Department: {self.department}"

e1 = Employee()
print(e1.display())
