from sudoku_game import SudokuGame
from helper import *

if __name__ == '__main__':
  displayIntro()
  game = SudokuGame()
  game.displayMatrix()
  while game.matrix != game.solvedMatrix:
    game.start()
  print("Congrats! You Won.")
