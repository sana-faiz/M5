from abc import ABC, abstractmethod

# Abstract Class
class Vehicle(ABC):

    @abstractmethod
    def speed(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass


# BMW Class
class BMW(Vehicle):

    def speed(self):
        print("BMW Speed: 250 km/h")

    def fuel_type(self):
        print("BMW Fuel Type: Petrol")


# Ferrari Class
class Ferrari(Vehicle):

    def speed(self):
        print("Ferrari Speed: 340 km/h")

    def fuel_type(self):
        print("Ferrari Fuel Type: Petrol")


# Polymorphism Function
def vehicle_details(vehicle):
    vehicle.speed()
    vehicle.fuel_type()
    print("----------------")


# Creating Objects
bmw = BMW()
ferrari = Ferrari()

# Applying Polymorphism
vehicle_details(bmw)
vehicle_details(ferrari)