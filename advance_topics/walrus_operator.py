# WALRUS OPERATOR (:=)
# allows you to assign a value to a variable as part of an expression.
num = [1, 2, 3, 4, 5]

while (n := len(num)) > 0:
    print(num.pop())








# Without Walrus Operator
foods = []
while True:
    f = input("What food do you like?: ")
    if f == "quit":
        break
    foods.append(f)


# With Walrus Operator
foods = []
while (f := input("What food do you like? (type 'quit' to stop): ")) != "quit":
    foods.append(f)
print("You like the following foods:", foods)
