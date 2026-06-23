import math

class Circle:

    # Constructor
    def __init__(self, radius):
        self.radius = radius
        print("Circle object created.")

    # Method to calculate area
    def area(self):
        return math.pi * self.radius ** 2

    # Method to calculate perimeter (circumference)
    def perimeter(self):
        return 2 * math.pi * self.radius

    # Destructor
    def __del__(self):
        print("Circle object destroyed.")


# List of radii
radii = [5, 7]

# Creating and displaying circle details using enumerate()
for count, r in enumerate(radii, start=1):
    circle = Circle(r)

    print("\nCircle", count)
    print("Radius:", r)
    print("Area:", round(circle.area(), 2))
    print("Perimeter:", round(circle.perimeter(), 2))

    del circle