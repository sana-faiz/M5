# Dog Class

class Dog:
    # Class Variable
    animal_type = "Dog"

    # Constructor (__init__ Method)
    def __init__(self, breed, age):
        # Instance Variables
        self.breed = breed
        self.age = age

    # Method to display details
    def display_details(self):
        print("Animal Type:", Dog.animal_type)
        print("Breed:", self.breed)
        print("Age:", self.age, "years")
        print("------------------")


# Creating Objects of Different Breeds
dog1 = Dog("German Shepherd", 3)
dog2 = Dog("Labrador", 5)

# Displaying Details
print("Dog 1 Details")
dog1.display_details()

print("Dog 2 Details")
dog2.display_details()