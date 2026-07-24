from abc import ABC, abstractmethod

# 1 & 5. Abstract base class
class Vehicle(ABC):
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def describe(self):
        return f"{self.make} {self.model}"

    @abstractmethod
    def wheels(self):
        pass


# 1. Car subclass
class Car(Vehicle):
    def wheels(self):
        return 4


# 2 & 3. Truck subclass using super() and overriding describe()
class Truck(Vehicle):
    def __init__(self, make, model, capacity):
        super().__init__(make, model)  # Initialize make and model
        self.capacity = capacity

    def describe(self):
        return f"{self.make} {self.model} with a capacity of {self.capacity}"

    def wheels(self):
        return 6


# 4. Polymorphism
vehicles = [
    Car("Toyota", "Corolla"),
    Truck("Volvo", "FH16", "20 tons"),
    Car("Honda", "Civic"),
    Truck("Ford", "F-750", "10 tons")
]

for vehicle in vehicles:
    print(vehicle.describe())
    print(f"Wheels: {vehicle.wheels()}")
    print("-" * 30)