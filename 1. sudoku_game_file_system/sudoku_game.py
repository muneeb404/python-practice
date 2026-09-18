from constants import (EMPTY_CELL)
from tabulate import tabulate
class SudokuGame:
	def __init__(self, matrix, solved_matrix):
		self.__matrix = matrix
		self.__solvedMatrix = solved_matrix
		self.__rowInput = None
		self.__colInput = None
		self.__numInput = None

	def __str__(self):
		return tabulate(self.__matrix, tablefmt="fancy_grid")

	def isValueEmpty(self):
		if self.__matrix[self.__rowInput][self.__colInput] == EMPTY_CELL:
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

	def input_handler(self, row, col, num):
		self.__rowInput = row
		self.__colInput = col
		self.__numInput = num

	def result_handler(self):
		if self.__matrix != self.__solvedMatrix:
			return True
		return False

	def gridMatched(self):
		if self.__matrix == self.__solvedMatrix:
			return True
		return False