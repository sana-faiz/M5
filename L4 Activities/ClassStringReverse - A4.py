# Class StringReverse

class StringReverse:

    # Constructor
    def __init__(self, text):
        # Private Attribute
        self.__text = text

    # Method to reverse string word by word
    def reverse_words(self):
        words = self.__text.split()
        reversed_words = words[::-1]
        return " ".join(reversed_words)

    # Special Function
    def __str__(self):
        return "Original String: " + self.__text


# Creating Object
obj = StringReverse("Python is easy to learn")

# Display Original String
print(obj)

# Display Reversed String
print("Reversed String:", obj.reverse_words())