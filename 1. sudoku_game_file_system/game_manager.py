from sudoku_game import SudokuGame
# from auth import User
from helper import (admin_choice, show_player_menu, show_admin_menu, update_process,
                    display_intro, check_level, getUserInput, handle_move_feedback, remove_random_spaces)
from tabulate import tabulate


def player_process():
  show_player_menu()
  display_intro()
  get_game_level = check_level()
  game = SudokuGame(get_game_level)
  print(game)
  
  while game.resultHandler():
    row, col, num = getUserInput()
    game.inputHandler(row, col, num)
    handle_move_feedback(game)
  print("\n\nCongrats! You Won.\n\n")

def admin_process():
  show_admin_menu()
  admin_select = admin_choice()

  if admin_select == "play":
    display_intro()
    get_game_level = check_level()
    game = SudokuGame(get_game_level)
    print(game)
    while game.resultHandler():
      row, col, num = getUserInput()
      game.inputHandler(row, col, num)
      handle_move_feedback(game)
    print("\n\nCongrats! You Won.\n\n")

  elif admin_select == "update":
    matrix, admin_file_input = update_process()

    if admin_file_input == 1:
      updated_matrix = remove_random_spaces(matrix, 30)
    elif admin_file_input == 2:
      updated_matrix = remove_random_spaces(matrix, 40)
    elif admin_file_input == 3:
      updated_matrix = remove_random_spaces(matrix, 51)
  
    print(tabulate(updated_matrix, tablefmt="fancy_grid"))

  else:
    print("Invalid choice")