# The enumerate() function in Python is 
# used to iterate over an iterable while keeping track of both the index and the value.
# It returns pairs in the form (index, element). 


list1 = ["Harry", "Rohan", "Shubham"]
for i, item in enumerate(list1):
    print(i, item)







a = ["x", "y", "z"]
e = enumerate(a)

print(next(e))
print(next(e))

print(type(e))  # <class 'enumerate'>

# print(e[0])  # This will raise an error because enumerate object is not subscriptable
