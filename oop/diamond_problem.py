# Multiple Inheritance (Diamond Problem)

class A:
    def fun(self):
        print("In class A")

class B(A):
    def fun(self):
        print("In class B")

class C(A):
    def fun(self):
        print("In class C")

class D(B, C): # D inherits from both B and C, which in turn inherit from A 
    pass

a = D()
a.fun()

# The method resolution order (MRO) determines the order in which
# base classes are searched when executing a method.
print(D.__mro__) # ------ this show classes order in tuple form
print(D.mro())   # ------ this show classes order in list form



# C3 LINEARIZATION in MRO

# Python uses the C3 linearization algorithm to decide 
# the order in which classes are searched when a method is called.


# Using super() for Solving the Diamond Problem

class A:
    def greet(self):
        print("Hello from A")

class B(A):
    def greet(self):
        super().greet()
        print("Hello from B")

class C(A):
    def greet(self):
        super().greet()
        print("Hello from C")

class D(B, C):
    def greet(self):
        super().greet()
        print("Hello from D")   

d = D()
d.greet()