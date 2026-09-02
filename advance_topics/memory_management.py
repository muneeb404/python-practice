# Types of memory management in Python
# 1. Stack Memory
#       references, method calls, and local variables are stored in stack memory.
# 2. Private Heap Memory
#       objects and data structures are stored in the private heap memory.

# for example: X = 10 , in this case:
#               the value 10 is stored in the private heap memory
#               the reference X is stored in the stack memory.

x = 10
print(type(x))  # <class 'int'> 
print(id(x))    # memory address of the value 10

y = x           # the reference y is stored in the stack memory and points to the same value 10 in the private heap memory
print(type(y))  # <class 'int'> 
print(id(y))    # memory address of the value 10

if id(x) == id(y):
    print("x and y point to the same value in memory.")

y = y + 1       
print(type(y))  # <class 'int'>
print(id(y))    # memory address of new value 11 will be different from the memory address of value 10

if id(x) != id(y):
    print("Now x and y point to different values in memory.")


# When one object is stored in heap memory, it can be accessed by multiple references stored in stack memory.

# Garbage Collection in Python:
#       Python automatically manages memory allocation and deallocation. 
#       When an object is no longer referenced by any variable, it becomes eligible for garbage collection.
#     gc.enable()   - enables garbage collection
#     gc.disable()  - disables garbage collection

# Dead Objects: 
#       Objects that are no longer referenced by any variable and 
#       are eligible for garbage collection are called dead objects.

# Reference Counting:
#       Python uses reference counting to keep track of the number of references to an object.

# Duck Typing and why python is called a dynamically typed language:
#       Duck typing is a concept in programming where the type or class of an object is 
#       determined by its behavior (methods and properties) rather than its explicit declaration.  

# Python is a dynamically typed language because it evaluates variable types at runtime
# rather than compile-time, meaning you do not need to explicitly declare variable types before using them