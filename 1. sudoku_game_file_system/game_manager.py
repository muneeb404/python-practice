from sudoku_game import SudokuGame
from helper import (admin_choice, show_player_menu, show_admin_menu, update_process,
                    display_intro, check_level, get_user_input, handle_move_feedback, update_current_matrix)


def run_sudoku_game():
  display_intro()
  get_matrix, get_solved_matrix = check_level()
  game = SudokuGame(get_matrix, get_solved_matrix)
  print(game)
  
  while game.resultHandler():
    row, col, num = get_user_input()
    game.inputHandler(row, col, num)
    handle_move_feedback(game)
  print("\n\nCongrats! You Won.\n\n")

def player_process():
  show_player_menu()
  run_sudoku_game()

def admin_process():
  admin_select = ""
  while(1):
    show_admin_menu()
    admin_select = admin_choice()

    if admin_select == "play":
      run_sudoku_game()

    elif admin_select == "update":
      matrix, admin_mode_input = update_process()
      update_current_matrix(matrix, admin_mode_input)
    
    elif admin_select == "exit":
      break
    else:
      print("Invalid choice")