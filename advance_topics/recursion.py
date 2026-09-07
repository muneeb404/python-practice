def factorial(n):
    if n <= 0:  # Base case
        return 1
    else:       # Recursive case
        return n * factorial(n - 1)

input_number = int(input("Enter a number to calculate its factorial: "))
print(factorial(input_number))