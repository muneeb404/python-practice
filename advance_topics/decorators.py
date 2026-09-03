# DECORATORS 
# a function is passed as an argument to another function and
# then they return a new function that is result of the combination of two functions.

# WHY WE USE DECORATORS?
# we use decorator functions to modify the behaviour of existing function without changing its original code.

# funcitons executes when we call them with parenthesis
# everything in Python is an object, including functions.
# a function can be nested within another function
# a function can return another function
# a function can be pass to another function as an arguments


# we can also use @decorator syntax to apply a decorator to a function.
def outer_func(func):
    def inner_func():
        print('This Is Inner Func')
        return func()

    print("Before Return")
    return inner_func

@outer_func
def argumental_func():
    print("This Is Argumental Func")

argumental_func()

# ------------------------------------------------------------------

def decorator_func(func):
    def wrapper_func():
        print("wrapper_func Worked")
        return func()
    print("decorator_func worked")
    return wrapper_func

def show():
    print("Show Worked")
decorator_show = decorator_func(show)
decorator_show()


#Alternative
@decorator_func
def display():
    print('display worked')
    
display()

# -------------------------------------------------------------------
import datetime
def log_date_time_decorator(func):
    def wrapper_func():
        print(f"Function name is {func.__name__}")
        print(f"Run on: {datetime.datetime.today().strftime('%Y-%m-%d %H:%M:%S')}")
        func()
    return wrapper_func

import time

@log_date_time_decorator
def displayDailyCronJob():
    time.sleep(5)
    print("Display Daily Cron Job")
    print("----------------------------------------------Completed")

@log_date_time_decorator
def displayMonthlyCronJob():
    time.sleep(5)
    print("Display Monthly Cron Job")
    print("----------------------------------------------Completed")

@log_date_time_decorator
def displayAnnualCronJob():
    time.sleep(5)
    print("Display Annual Cron Job")
    print("----------------------------------------------Completed")

displayDailyCronJob()
displayMonthlyCronJob()
displayAnnualCronJob()

# ------------------------------------------------------------------------

# Python program to demonstrate
# decorators

def msg_decorator(func):
    
    # Inner function
    def msg_wrapper(msg):
        print("A decorated line:", func(msg))
        
    return msg_wrapper

# Using the decorator
@msg_decorator
def print_name(name):
    return name

print_name("Muneeb")