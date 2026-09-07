# Boolean Values: 
# True and False represent binary logic states used to control decision-making and program flow.

# Comparison Operators: 
# Symbols like == (equal) or > (greater than) evaluate relationships between values to return a boolean result.

# Logical Operators: 
# and, or, and not combine or invert multiple boolean conditions to build complex evaluation logic.

# Membership & Identity: 
# in checks if an item exists inside a collection, while is verifies if two variables point to the exact same object in memory.

# Built-in Functions: 
# Tools like bool() convert values to booleans, isinstance() checks data types, and all() / any() evaluate entire lists of conditions at once.

# ----------------------------------------------------------------------


# Booleans — bool
# bool is literally a subclass of int.
print(issubclass(bool, int))  # True
print(True + True)            # 2  (bool used as int!)
print(True == 1)              # True
print(False == 0)             # True

# class bool(int): 
#       (conceptually — this is how CPython models it)

# Truthy and falsy values
#       False, None, 0, 0.0, 0j, '', [], (), {}, set(), range(0) ------------------ Falsy Values
#       Everything else is considered True ---------------------------------------- Truthy Values

# ALL and ANY functions are used to check the truthiness of elements in an iterable (like a list or tuple).
#       all(iterable) returns True if all elements in the iterable are truthy, otherwise it returns False.
#       any(iterable) returns True if at least one element in the iterable is truthy, otherwise it returns False.


# isInstance() function 
#       is used to check if an object is an instance of a specific class or a subclass thereof.
print(isinstance(True, bool))  # True