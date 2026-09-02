# map, filter, reduce


nums = [1, 2, 3, 4, 5]

# map: apply a function to every element
squared = map(lambda x: x ** 2, nums)
print(list(squared))  # [1, 4, 9, 16, 25]

# filter: keep elements where function returns True
evens = filter(lambda x: x % 2 == 0, nums)
print(list(evens))  # [2, 4]

# reduce: fold the iterable into a single value (needs import!)
from functools import reduce
total = reduce(lambda acc, x: acc + x, nums)
print(total)  # 15