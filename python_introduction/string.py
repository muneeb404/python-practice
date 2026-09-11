
                              # STRINGS ARE IMMUTABLE IN PYTHON
# string methods make a new string and return it, they do not change the original string


randomString = "Hello, World!"
anotherString = "PythonProgramming"

# print(randomString[0:5])  # Output: 'Hello'


# this is string slicing with skip in python
print(randomString[0:14:2])  # Output: 'Hlo ol!' 
print(anotherString[2:15:2])  # Output: 'toPormig'


print(randomString[0:])  # Output: 'Hello, World!'
print(randomString[:5])  # Output: 'Hello'


print(len(randomString))  # Output: 14
print(randomString.upper())  # Output: 'HELLO, WORLD!'
print(randomString.lower())  # Output: 'hello, world!'
print(randomString.replace("World", "Python"))  # Output: 'Hello, Python!' 
print(randomString.split(","))  # Output: ['Hello', ' World!']
print(randomString.endswith("!"))  # Output: True
print(randomString.startswith("Hello"))  # Output: True
print(randomString.find("World"))  # Output: 7
print(randomString.count("o"))  # Output: 2
print(randomString.capitalize())  # Output: 'Hello, world!'


stringWithSpaces = "Hello,  World!"
print(stringWithSpaces)
print(stringWithSpaces.find("  "))  
print(stringWithSpaces.replace("  ", " "))  # Output: 'Hello, World!'

name = 'Muneeb'
role = 'Python Developer'

#How To Use f-string
print(f"Hello, My name is {name} and I'm {role}")

#How To Use format Operator
print(("Hello, My name is {} and I'm {}").format(name,role))