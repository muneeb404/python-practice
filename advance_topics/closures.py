# How Closures are Created

# A closure is formed when:
#     A function is defined inside another function (nested function).
#     The inner function references variables from the outer function.
#     The outer function returns the inner function.

def outer_function(x):
    # Outer function: takes 'x' and defines inner_function
    def inner_function(y):
        return x + y  # 'x' is remembered from outer_function
    return inner_function  # Returns inner function (closure)

# Create a closure with x = 10
closure = outer_function(10)

# Call the closure with different values of 'y'
print(closure(5)) 
print(closure(20))


# EXAMPLE 2

def make_multiplier(factor):
    def multiplier(x):
        return x * factor   # 'factor' comes from the enclosing scope
    return multiplier

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15