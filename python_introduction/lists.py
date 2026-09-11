                            # LISTS(ARRAYS) ARE MUTABLE IN PYTHON
# Lists are mutable, which means we can add, remove, or modify elements in a list.

fruits = []

def add_fruit(fruit):
    fruits.append(fruit)
    print(f"{fruit} has been added to the list.")
    

# fruitInput = input("Enter a fruit to add to the list: ")
# add_fruit(fruitInput)
# fruitInput = input("Enter a fruit to add to the list: ")
# add_fruit(fruitInput)
# fruitInput = input("Enter a fruit to add to the list: ")
# add_fruit(fruitInput)
# fruitInput = input("Enter a fruit to add to the list: ")
# add_fruit(fruitInput)
# fruitInput = input("Enter a fruit to add to the list: ")
# add_fruit(fruitInput)

print("Current list of fruits:", fruits)

# A list can also be created by passing an iterable 
# (such as tuple, string or another list) to the list() constructor.
a = list((1, 2, 3, 'apple', 4.5))  
print(a)

b = list("GFG")
print(b)

# Repetition of lists or product of lists can be done using the * operator.
c = [1, 2, 3] * 3
print(c)