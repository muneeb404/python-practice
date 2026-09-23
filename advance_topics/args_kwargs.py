# When you are not clear how many arguments you need to pass to a particular function, 
# then we use *args and **kwargs.


# The *args keyword represents a varied number of arguments.
# It is used to add together the values of multiple arguments
def sum(*hello):
    total = 0
    for a in hello:
        total = total + a
        print(total)

sum(1,2,3,4,5)



# The **kwargs keyword represents an arbitrary number of arguments that are passed 
# to a function. **kwargs keywords are stored in a dictionary.
def show(**kwargs):
    print(kwargs)

show(A=1,B=2,C=3)
