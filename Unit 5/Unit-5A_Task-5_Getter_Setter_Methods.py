
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

# Creating an object
s1 = Student("Bhavana", 85)

# Accessing private attribute using getter
print("Original Marks:", s1.get_marks())

# Modifying private attribute using setter
s1.set_marks(95)

# Displaying updated marks
print("Updated Marks:", s1.get_marks())

