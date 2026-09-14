from sudoku_game import SudokuGame
# from auth import User
from helper import (admin_choice, show_player_menu, show_admin_menu, update_process,
                    display_intro, check_level, getUserInput, handle_move_feedback)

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
    update_process()
  else:
    print("Invalid choice")