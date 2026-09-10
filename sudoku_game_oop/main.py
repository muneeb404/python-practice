from sudoku_game import SudokuGame
from helper import *

if __name__ == '__main__':
  displayIntro()
  gameLevel = checkLevel()
  game = SudokuGame(gameLevel)
  print(game)
  
  while game.resultHandler():
    row, col, num = getUserInput()
    game.inputHandler(row, col, num)
    handleMoveFeedback(game)
  print("\n\nCongrats! You Won.\n\n")
