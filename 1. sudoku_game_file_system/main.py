from sudoku_game import SudokuGame
from auth import User
from helper import (user_details_input, admin_choice, 
                    display_intro, check_level, getUserInput, handle_move_feedback)
from game_manager import (player_process, admin_process)

if __name__ == '__main__':
  username, password = user_details_input()
  user = User(username, password)
  is_user_present = user.login()

  if (is_user_present):
    role = user.get_user_role()
    # check_user_role(role)
    if role == "admin":
      admin_process()
    elif role == "player":
      player_process()
  else:
    print("NOT FOUND TRY AGAIN") 
