
# Parent class 1
class Father:
    def father(self):
        print("Father class")

# Parent class 2
class Mother:
    def mother(self):
        print("Mother class")

# Child class
class Child(Father, Mother):
    def child(self):
        print("Child class")

# Creating object
c = Child()

c.father()
c.mother()
c.child()

