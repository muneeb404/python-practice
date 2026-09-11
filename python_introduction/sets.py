                       # SETS ARE UNORDERED COLLECTIONS OF UNIQUE ELEMENTS.
# Sets are mutable, which means we add/remove elements from a set. However, sets do not allow duplicate elements.
# Repetition of elements is not allowed in sets. If we try to add a duplicate element, it will be ignored.


s = {10, 50, 20}
print(s)
print(type(s))

# emptySet1 = {}    # This is not a set, this is a dictionary.
emptySet2 = set() # This is the correct way to create an empty set in Python. 
                  # Using {} creates an empty dictionary, not a set.
# print(emptySet1)
# print(type(emptySet1)) # This is a dictionary, not a set
# print(emptySet2)
# print(type(emptySet2))


# type casting using set() constructor to create a set from a list, tuple, or string.
s = set(["a", "b", "c"])
print(s)