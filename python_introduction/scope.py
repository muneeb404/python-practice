
x=10
def outer():
  x=14
  print(f"the value of x in outer function is {x}") 
  def inner():
    print(f"the value of x in inner function is {x}")
    return
  inner()
  return
outer()
print(f"the global value of x is {x}")