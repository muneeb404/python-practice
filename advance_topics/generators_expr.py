# Generator Expressions

# A generator expression is a shorter and more compact way 
# to create a generator without using a function or yield. 

generator = (num ** 2 for num in range(10)) 
for num in generator:
    print(num)


# How Generator Expressions are different from list comprehensions??

# It looks similar to a list comprehension, 
# but uses parentheses () instead of brackets [].
