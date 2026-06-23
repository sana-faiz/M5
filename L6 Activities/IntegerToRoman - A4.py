class RomanNumber:

    # Constructor
    def __init__(self, number):
        self.number = number

    # Method to convert integer to Roman
    def to_roman(self):
        roman_values = [
            (1000, "M"), (900, "CM"),
            (500, "D"), (400, "CD"),
            (100, "C"), (90, "XC"),
            (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"),
            (5, "V"), (4, "IV"),
            (1, "I")
        ]

        num = self.number
        roman = ""

        for value, symbol in roman_values:
            while num >= value:
                roman += symbol
                num -= value

        return roman

    # Operator Overloading
    def __add__(self, other):
        return RomanNumber(self.number + other.number)

    # Special Function
    def __str__(self):
        return self.to_roman()


# User Input
num = int(input("Enter an integer: "))

# Object Creation
obj = RomanNumber(num)

print("Roman Numeral:", obj)

# Demonstrating Operator Overloading
obj1 = RomanNumber(10)
obj2 = RomanNumber(15)

result = obj1 + obj2

print("\nOperator Overloading Example")
print("10 in Roman =", obj1)
print("15 in Roman =", obj2)
print("10 + 15 =", result)