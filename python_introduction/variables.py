# Integers — int
# Python's int has arbitrary precision — no overflow, ever (limited only by memory).
x = 2 ** 1000  # a 302-digit number, computed exactly, no overflow
print(x)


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






# Complex numbers — complex
z = 3 + 4j            # 'j' suffix, not 'i' (engineering convention)
print(z.real)         # 3.0
print(z.imag)         # 4.0
print(abs(z))         # 5.0  — magnitude, via Pythagorean theorem
print(z.conjugate())  # (3-4j)
print(z)              # (3+4j)

z2 = complex(3, 4)    # equivalent constructor form
print(z2)             # (3+4j)
print(z * z2)         # arithmetic just works: (-7+24j)