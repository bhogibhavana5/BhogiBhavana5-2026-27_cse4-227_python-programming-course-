
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print("Constructor is called")

    def display(self):
        print("Student Name:", self.name)
        print("Student Age:", self.age)

# Creating an object
s1 = Student("Bhavana", 18)

# Calling the method
s1.display()

