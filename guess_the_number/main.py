import random 

n = random.randint(1, 100)
a = 0
guess = 0

while True:
  try:
    guess += 1
    a = int(input("Guess the number "))
    if (a > n):
      print("Lower Number Please!")
    elif(a < n):
      print("Higher Number Please!")
    else:
      print (f"You guessed the right number {n} in {guess} attempts.")
      break
  except ValueError:
    print("Please enter a valid number.")

  