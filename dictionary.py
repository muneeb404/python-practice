                                # DICTIONARY(OBJECTS) IN PYTHON
# A dictionary is a collection of key-value pairs. Each key is unique and maps to a value. 
# Dictionaries are mutable, which means we can add, remove, or modify key-value pairs in a dictionary.

randomDictionary = {
  "name": "John",
  "age": 30,
  "city": "New York"
}
a = {"x": 1, "y": 2}
print(a)

# this is another way to create a dictionary using the dict() constructor
b = dict(name="Sam", age=20)
print(b)

print(randomDictionary)  # Output: {'name': 'John', 'age': 30, 'city': 'New York'}
print(randomDictionary.keys())  # Output: dict_keys(['name', 'age', 'city'])
print(randomDictionary.values())  # Output: dict_values(['John', 30, 'New York'])