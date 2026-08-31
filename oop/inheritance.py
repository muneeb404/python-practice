#                                  INHERITANCE IN PYTHON
# Ineritance in Python allows a class to inherit attributes and methods from another class. 
# The class that is inherited from is called the parent class or base class, 
# and the class that inherits is called the child class or derived class.

class Parent:
    def func1(self):
        print("This function is in parent class.")

class Child(Parent):
    def func2(self):
        print("This function is in child class.")

obj = Child()
obj.func1()
obj.func2()


class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print("Animal name:", self.name)

class Dog(Animal):
    def sound(self):
        print(self.name, "barks")

d = Dog("Buddy")
# Inherited method
d.info()     
d.sound()

