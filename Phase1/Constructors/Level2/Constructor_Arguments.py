class Product:
    def __init__(self,Name="Unknown",Price=0,Quantity=1):
        self.Name = Name
        self.Price = Price
        self.Quantity = Quantity



P1 = Product()
print(P1.__dict__)        
P2 = Product("Laptop",50000,1)
print(P2.__dict__)        
P3 = Product("Mouse",500,3)
print(P3.__dict__)        