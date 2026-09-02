# Generators provide value ON_THE_FLY or on the demand and they are memory efficient.

# Diff btw generators and lists:
# generators are lists like but they don't store the entire list in memory, instead they generate each value as needed.

# yield:
# is used to produce a value from a generator function and pause its execution, allowing it to be resumed later.

# GENERATOR FUNCTIONS:

def mera_Generator():
    for i in range(500000000000):
        yield i  # yield produces a value and pauses the function's execution

gen = mera_Generator()

# print(next(gen))  # 0
# print(next(gen))  # 1
# print(next(gen))  # 2


for j in gen:
    print(j)