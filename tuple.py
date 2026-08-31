# TUPLES ARE IMMUTABLE IN PYTHON
# tuple is basic data structure in python which is used to store multiple items in a single variable.

emptyTuple = ()
print(emptyTuple)  # Output: ()

oneElementTuple = ("apple",) # Note the comma after the single element
print(oneElementTuple)  # Output: ('apple',)

randomTuple = ("apple", "banana", "cherry")
print(randomTuple)


# *operator is used in tuple unpacking to grab multiple items into a list.
# This is useful to extract just a few specific elements and collect the rest together.
tup = (1, 2, 3, 4, 5)
a, *b, c = tup
print(a) 
print(b) 
print(c)