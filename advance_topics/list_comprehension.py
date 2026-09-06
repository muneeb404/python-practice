# List Comprehension in Python

# concise way to create new lists by applying an expression 
# to each item in an existing iterable like a list, tuple or range.

# SYNTAX: [ (expression) for (item) in (iterable) if (condition) ]

a = [1, 2, 3, 4, 5]
res = [val for val in a if val % 2 == 0]
print(res)

b = [5, 12, 7, 18, 3, 20]
result = [x ** 3 for x in b if x < 15]
range = [x ** 3 for x in range(11)]
print(result)
print(range)

words = ['python', 'list', 'comprehension']
unique_starting_letters = {word[0].upper() for word in words}
print(unique_starting_letters)
print(type(unique_starting_letters))

# TERNARY OPERATOR
# SYNTAX: [ (if-true) if (condition) else (if-false) ]

discount = 10
result = 5 if discount < 11 else 15
print(result)