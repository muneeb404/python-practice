from sudoku_game import SudokuGame
from auth_user import User
from helper import (user_details_input)
from game_manager import (player_process, admin_process)

if __name__ == '__main__':
  username, password = user_details_input()
  user = User(username, password)
  is_user_present = user.login()

  if (is_user_present):
    role = user.get_user_role()
    if role == "admin":
      admin_process()
    elif role == "player":
      player_process()
  else:
    print("NOT FOUND TRY AGAIN") 
