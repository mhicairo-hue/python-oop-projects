class Car:
    def __init__(self, model):
        self.model = model


class Driver:
    def __init__(self, name):
        self.name = name

    def drive(self, car):
        print(f"{self.name} is driving {car.model}")


car = Car("Toyota")
driver = Driver("Ahmed")

driver.drive(car)