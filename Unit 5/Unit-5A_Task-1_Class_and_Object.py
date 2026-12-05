
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

# Creating an object
s1 = Student("Bhavana", 18)

# Accessing attributes
print("Name:", s1.name)
print("Age:", s1.age)

# Accessing method
s1.display()

