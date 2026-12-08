from abc import ABC, ____

class Shape(____):
    @____
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * ____

r = Rectangle(____, ____)  # e.g. 5, 3
print("Area:", r.____())
