from constant import *
from tabulate import tabulate
from helper import *
class SudokuGame:
  def __init__(self, gameLevel):
    self.__matrix = gameLevel
    self.__solvedMatrix = SOLVED_MATRIX_GRID
    self.__rowInput = None
    self.__colInput = None
    self.__numInput = None

  def __str__(self):
    return tabulate(self.__matrix, tablefmt="fancy_grid")

  def getRowInput(self):
    return self.__rowInput
  
  def setRowInput(self, rowInput):
    self.__rowInput = rowInput

  def getColInput(self):
    return self.__colInput
  
  def setColInput(self, colInput):
    self.__colInput = colInput

  def getNumInput(self):
    return self.__numInput
  
  def setNumInput(self, numInput):
    self.__numInput = numInput

  def isValueEmpty(self):
    if self.__matrix[self.__rowInput][self.__colInput] == " ":
      return True
    return False

  def isValueCorrect(self):
    if self.__numInput == self.__solvedMatrix[self.__rowInput][self.__colInput]:
      return True
    return False
  
  def checkResult(self):
    if self.isValueEmpty() and self.isValueCorrect():
      self.__matrix[self.__rowInput][self.__colInput] = self.__numInput 
      return True
    return False

  def inputHandler(self, row, col, num):
    self.__rowInput = row
    self.__colInput = col
    self.__numInput = num

  def resultHandler(self):
    if self.__matrix != self.__solvedMatrix:
      return True
    return False
