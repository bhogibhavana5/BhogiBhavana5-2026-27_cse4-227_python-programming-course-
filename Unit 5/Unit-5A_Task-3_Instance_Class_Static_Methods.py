
class Student:
    school = "ABC College"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Instance method
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

    # Class method
    @classmethod
    def show_school(cls):
        print("School:", cls.school)

    # Static method
    @staticmethod
    def welcome():
        print("Welcome to Python Programming")


# Creating an object
s1 = Student("Bhavana", 18)

# Calling instance method
s1.display()

# Calling class method
Student.show_school()

# Calling static method
Student.welcome()

