# Range in loops 
n = 17
for i in range(0, n):
    print(i)

# Range with length in loops
a = ["geeks", "for", "geeks"]
for idx in range(len(a)):
    print(a[idx])

n = [121, 2, 3, 4, 5]
for key in n:
    print(key)

# While loop 
cnt = 0
while (cnt < 3):
    cnt = cnt + 1
    print("Hello Geek")

# infinite loop
# while (True):
#     print("Hello Geek")


# Nested Loops 
for i in range(1,6):
    for j in range(1, i+1):
        print("*", end="")
    print()

