                            # LISTS(ARRAYS) ARE MUTABLE IN PYTHON
# Lists are mutable, which means we can add, remove, or modify elements in a list.

fruits = []

def add_fruit(fruit):
    fruits.append(fruit)
    print(f"{fruit} has been added to the list.")
    

fruitInput = input("Enter a fruit to add to the list: ")
add_fruit(fruitInput)
fruitInput = input("Enter a fruit to add to the list: ")
add_fruit(fruitInput)
fruitInput = input("Enter a fruit to add to the list: ")
add_fruit(fruitInput)
fruitInput = input("Enter a fruit to add to the list: ")
add_fruit(fruitInput)
fruitInput = input("Enter a fruit to add to the list: ")
add_fruit(fruitInput)

print("Current list of fruits:", fruits)


