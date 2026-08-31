# define a class
class Dog:
  sound = "bark"  # class attribute

  #constructor method which calls automatically when object created.
  def __init__(self, name = "Dogesh", age = 20): 
    self.name = name
    self.age = age

  # string representation of the object
  def __str__(self):
    return f"{self.name} is {self.age} years old and makes a {self.sound} sound."

tommy = Dog() # create an instance(object) of the Dog class 

print(tommy.sound)
tommy.sound = "woof"  # instance attribute
print(tommy.sound)
print(tommy.name)

puppy = Dog("Puppy", 4) # create an instance
print(puppy.name)
print(puppy.age)
print(puppy.sound) # access class attribute

# string representation of the object
print(tommy) # calls the __str__ method
print(puppy) # calls the __str__ method


# self keyword refers to the current object of a class
# used inside class methods to access and modify the attributes and methods of that object
class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    def display(self):
        print(self.name, "works in", self.department)

employee = Employee("Emma", "Sales")
employee.display()


# super() function is used to call methods from a parent (superclass)
class Parent:
    def show(self):
        print("This is Parent class method")

class Child(Parent):
    def show(self):
        super().show()   # Calling parent method
        print("This is Child class method")

obj = Child()
obj.show()

# Class Methods: A class method is a method that is bound to the class and not the instance of the class. 
# It takes cls as the first parameter instead of self.

class MyClass:
    class_variable = "I am a class variable"

    @classmethod
    def class_method(cls):
        print("This is a class method.")
        print("Accessing class variable:", cls.class_variable)

# Calling the class method using the class name
obj = MyClass()
obj.class_method()