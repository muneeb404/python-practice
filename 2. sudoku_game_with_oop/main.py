from sudoku_game import SudokuGame
from helper import (display_intro, check_level, getUserInput, handle_move_feedback)

if __name__ == '__main__':
  display_intro()
  get_game_level = check_level()
  game = SudokuGame(get_game_level)
  print(game)
  
  while game.resultHandler():
    row, col, num = getUserInput()
    game.inputHandler(row, col, num)
    handle_move_feedback(game)
  print("\n\nCongrats! You Won.\n\n")
