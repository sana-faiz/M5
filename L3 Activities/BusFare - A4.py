# Parent Class
class Vehicle:

    def __init__(self, seating_capacity, fare_per_person):
        self.seating_capacity = seating_capacity
        self.fare_per_person = fare_per_person

    def calculate_fare(self):
        return self.seating_capacity * self.fare_per_person


# Child Class
class Bus(Vehicle):

    def __init__(self, seating_capacity, fare_per_person):
        # Using super() keyword
        super().__init__(seating_capacity, fare_per_person)

    def calculate_fare(self):
        total_fare = super().calculate_fare()
        return total_fare


# Creating Bus Object
bus = Bus(50, 100)

print("Seating Capacity:", bus.seating_capacity)
print("Fare Per Person:", bus.fare_per_person)
print("Total Fare:", bus.calculate_fare())

# Checking Inheritance
print("Is Bus subclass of Vehicle?", issubclass(Bus, Vehicle))