class Laptop:
    def __init__(self,Lname,ram,cost):
        self.Lname = Lname
        self.ram = ram
        self.cost = cost


l1 = Laptop("Dell","16GB",50000)        
l2 = Laptop("Hp","32GB",70000)        
l3 = Laptop("Lenovo","8GB",20000)        


print(l1.__dict__)
print(l2.__dict__)
print(l3.__dict__)