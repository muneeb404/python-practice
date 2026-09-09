from constant import *
from tabulate import tabulate

class SudokuGame:
  def __init__(self):
    self.matrix = MATRIX_GRID
    self.solvedMatrix = SOLVED_MATRIX_GRID

  def displayMatrix(self):
    print(tabulate(self.matrix, tablefmt="fancy_grid"))
  
  def compareValues(self, row, column, number):
    if self.matrix[row][column] != " ":
      print("\nThe position you selected is not empty or 0. \nPlease select another position.")
      return
    else: 
      print("\nYou selected the correct position")

    if number == self.solvedMatrix[row][column]:
      print(f"\nCongrats! You choose the correct number: {self.solvedMatrix[row][column]}.")
      self.matrix[row][column] = number 

      print("\nThe updated matrix is: \n")
      self.displayMatrix()
    else:
      print("\nBut, Your number is not correct. Try Again!\n")

  def checkValidInput(self, inputText, minValue = 0, maxValue = 8):
    while True:
      try:
        userValue = int(input(inputText))
        if minValue <= userValue <= maxValue:
          return userValue
        print("Invalid input! Please add a valid input between 0 to 8 number")
      except ValueError: 
        print("Invalid input! Please enter a valid number.")

  def start(self):
    user_row    = self.checkValidInput("\nEnter Row (0-8): ")
    user_column = self.checkValidInput("\nEnter Column (0-8): ")
    user_number = self.checkValidInput("\nEnter Number (1-9): ")

    print(f"\nYou selected the row-{user_row}, column-{user_column} \nand the number you selected is {user_number}")

    self.compareValues(user_row, user_column, user_number)