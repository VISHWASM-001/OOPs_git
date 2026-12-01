class Car:
    Brand = "Toyota"
    color = "Red"

    def start(self):
        print("Car is starting")

    def stop(self):
        print("Car is stopping")


c1 = Car()
c1.start()  # Output: Car is starting
c1.stop()   # Output: Car is stopping
print(f"Brand: {c1.Brand}, Color: {c1.color}")  # Output: Brand: Toyota, Color: Red