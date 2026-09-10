from sudoku_game import SudokuGame
from helper import *

if __name__ == '__main__':
  displayIntro()
  gameLevel = checkLevel()
  game = SudokuGame(gameLevel)
  print(game)
  while game.matrix != game.solvedMatrix:
    game.run()
  print("Congrats! You Won.")
