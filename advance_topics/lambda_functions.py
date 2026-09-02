# Functions are objects
# In Python, functions are first-class objects

def greet(name):
    return f"Hello, {name}"

print(greet)            # <function greet at 0x7f8c1c2e3d30>
# we have to call the function with parentheses to execute it and get the return value


# everything in Python is an object, including functions. 
# Functions can be assigned to variables, passed as arguments to other functions, and returned from other functions.
say_hi = greet          # assign function to another name


print(say_hi("Muneeb")) # Hello, Muneeb
print(type(greet))      # <class 'function'>

# --------------------------------------------------------------------------------

# Lambdas — anonymous functions
# A lambda is a small, anonymous (nameless) function — 
# written in one line, no def, no return keyword (it returns automatically).
# restriction: a lambda body is a single expression, not a block of statements.
square = lambda x: x ** 2
print(square(5))  # 25

square = lambda x: x * x
print(square(5))   # 25

# allowed - expression only
add = lambda a, b: a + b

# NOT allowed - this would be a syntax error
# bad = lambda x: 
#     y = x + 1
#     return y

# ----------------------------------------------------------------------------------



# functions can be pass to another functions as arrguements and
# can be returned from other functions.
def outer_func(func):
    def inner_func():
        print('This Is Inner Func')
        return func()

    print("Before Return")
    return inner_func

def argumental_func():
    print("This Is Argumental Func")

variable_outer_func = outer_func(argumental_func)
print("Before Executing Variable Outer Func")
variable_outer_func()
