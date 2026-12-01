class calculator:
    def add(self, a, b):
        print(a + b)

    def subtract(self, a, b):
        print(a - b)

    def multiply(self, a, b):
        print(a * b)

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        print(a / b)


c1 = calculator()
c1.add(10, 20)        # Output: 30
c1.subtract(20, 10)   # Output: 10
c1.multiply(10, 20)   # Output: 200
c1.divide(20, 10)     # Output: 2.0


