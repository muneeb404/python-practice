from collections import Counter

# 1. From an iterable (list, string, tuple, etc.)
c1 = Counter(['apple', 'banana', 'apple', 'cherry', 'banana', 'banana'])
# Result: Counter({'banana': 3, 'apple': 2, 'cherry': 1})

# 2. From a string (counts character frequencies)
c2 = Counter('abracadabra')
# Result: Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})

# 3. From a mapping or dictionary
c3 = Counter({'apple': 4, 'banana': 2})

# 4. From keyword arguments
c4 = Counter(apples=4, bananas=2)

print(c1)
print(c2)
print(c3)
print(c4)