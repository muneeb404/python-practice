from constant import *

def displayIntro():
  dashLine = "-" * 38
  starLine = "*" * 38
  introStr = f"\n{dashLine}\n{starLine}\n\n        WELCOME TO SUDOKU GAME        \n\n{starLine}\n{dashLine}\n"
  print(introStr)

def gameLevel():
  print("\nSelect Game Level:\n")
  print("1. Easy")
  print("2. Medium")
  print("3. Hard")
  while True:
    try:
      level = int(input("\nEnter your choice (1-3): "))
      if level in [1, 2, 3]:
        return level
      else:
        print("Invalid input! Please select a valid option (1-3).")
    except ValueError:
      print("Invalid input! Please enter a valid number.")

def checkLevel():
  level = gameLevel()
  if level == 1:
    return EASY_MATRIX_GRID
  elif level == 2:
    return MEDIUM_MATRIX_GRID
  elif level == 3:
    return HARD_MATRIX_GRID
  else:
    return EASY_MATRIX_GRID