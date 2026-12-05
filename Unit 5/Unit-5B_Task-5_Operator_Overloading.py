
class Number:
    def __init__(self, value):
        self.value = value

    # Overloading + operator
    def __add__(self, other):
        return Number(self.value + other.value)

    def display(self):
        print("Value:", self.value)

# Creating objects
n1 = Number(10)
n2 = Number(20)

# Adding objects using + operator
n3 = n1 + n2

# Displaying result
n3.display()

