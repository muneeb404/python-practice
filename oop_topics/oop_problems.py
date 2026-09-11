# Create a class “Programmer” for storing information of few programmers working at Microsoft

class Programmer:
  def __init__(self, name, age, role):
    self.name = name
    self.age = age
    self.role = role

  def printInfo(self):
    print(f"the name of programmer is {self.name}, age is {self.age} and role is {self.role}")

pg_one = Programmer("Muneeb", "22", "Dev")

pg_one.printInfo()

# Write a class “Calculator” capable of finding square, cube and square root of a number
# Also Add a static method in this problem, to greet the user with hello.

class Calculator:
  def __init__(self, value):
    self.value = value

  def getSquare(self):
    square = (self.value) ** 2
    print(f"Square is {square}")

  def getCube(self):
    cube = (self.value) ** 3
    print(f"Cube is {cube}")

  @staticmethod
  def printGreetings(): #this method dont need self parameter bcz it is static method
    print("Hello, Welcome to Calculatorrr")

object = Calculator(5)
object.printGreetings()
object.getSquare()
object.getCube()

# Create a class with a class attribute a; create an object from it and set ‘a’ directly using
# ‘object.a = 0’. Does this change the class attribute?
# Answer: yes it changes the class attribute bcz object/instance attribute overwrite the class attribute


# Can you change the self-parameter inside a class to something else (say “muneeb”)? Try
# changing self to “slf” or “muneeb” and see the effects

class Calculator:
  def __init__(muneeb, value):
    muneeb.value = value

  def getSquare(muneeb):
    square = (muneeb.value) ** 2
    print(f"Square is {square}")

  def getCube(muneeb):
    cube = (muneeb.value) ** 3
    print(f"Cube is {cube}")

object = Calculator(8)
object.getSquare()
object.getCube()