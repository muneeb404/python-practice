from constant import *
from tabulate import tabulate

class SudokuGame:
  def __init__(self, gameLevel):
    self.matrix = gameLevel
    self.solvedMatrix = SOLVED_MATRIX_GRID
    self.rowInput = None
    self.colInput = None
    self.numInput = None

  def __str__(self):
    return tabulate(self.matrix, tablefmt="fancy_grid")

  def isValueEmpty(self, row, column):
    if self.matrix[row][column] == " ":
      return True
    return False

  def isValueCorrect(self, row, column, number):
    if number == self.solvedMatrix[row][column]:
      return True
    return False
  
  def compareValues(self, row, column, number):
    if not self.isValueEmpty(row, column):
      print("\nThe position you choose is not EMPTY!!!\n")
      return  

    if self.isValueCorrect(row, column, number):
      print(f"\nCongrats! You choose the correct number: {self.solvedMatrix[row][column]}.")
      self.matrix[row][column] = number 
      print("\nThe updated matrix is: \n")
      print(self)
    else:
      print("\nIncorrect number for this position!\n")

  def checkValidInput(self, inputText, minValue = 1, maxValue = 9):
    while True:
      try:
        userValue = int(input(inputText))
        if minValue <= userValue <= maxValue:
          return userValue
        print("Invalid input! Please add a valid input between 1 to 9 number")
      except ValueError: 
        print("Invalid input! Please enter a valid number.")

  def getUserInput(self):
    row_index    = self.checkValidInput("\nEnter Row (1-9): ")
    column_index = self.checkValidInput("\nEnter Column (1-9): ")
    self.rowInput = row_index - 1
    self.colInput = column_index - 1

    self.numInput = self.checkValidInput("\nEnter Number (1-9): ")
    print(f"\nYou selected the Row-{row_index}, Column-{column_index} \nand The Number is {self.numInput}")

  def run(self):
    self.getUserInput()
    self.compareValues(self.rowInput, self.colInput, self.numInput)