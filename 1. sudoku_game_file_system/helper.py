from constants import (EASY_MATRIX_GRID, MEDIUM_MATRIX_GRID, HARD_MATRIX_GRID, MIN_VALUE, MAX_VALUE, WELCOME_MSG)

def display_intro(inner_text = WELCOME_MSG) -> None:
  dashLine = "-" * 38
  starLine = "*" * 38
  introStr = f"\n{dashLine}\n{starLine}\n\n{inner_text}\n\n{starLine}\n{dashLine}\n"
  print(introStr)

def get_game_level() -> int:
  print("\nSelect Game Level:\n")
  print("1. Easy")
  print("2. Medium")
  print("3. Hard")
  while True:
    try:
      level = int(input("\nEnter your choice (1-3): "))
      if level in [1, 2, 3]:
        return level
      else:
        print("Invalid input! Please select a valid option (1-3).")
    except ValueError:
      print("Invalid input! Please enter a valid number.")

def check_level() -> list[list[int]]:
  level = get_game_level()
  if level == 1:
    return EASY_MATRIX_GRID
  elif level == 2:
    return MEDIUM_MATRIX_GRID
  elif level == 3:
    return HARD_MATRIX_GRID
  else:
    return EASY_MATRIX_GRID

def checkValidInput(inputText, minValue = MIN_VALUE, maxValue = MAX_VALUE):
  while True:
    try:
      userValue = int(input(inputText))
      if minValue <= userValue <= maxValue:
        return userValue
      print(f"\nInvalid input! Please add a valid input between {MIN_VALUE} to {MAX_VALUE} number")
    except ValueError: 
      print(f"\nInvalid input! Please enter a valid number between {MIN_VALUE} and {MAX_VALUE}.")

def getUserInput() -> tuple[int, int, int]:
  row_index    = checkValidInput("\nEnter Row (1-9): ")
  column_index = checkValidInput("\nEnter Column (1-9): ")
  rowInput = row_index - 1
  colInput = column_index - 1

  numInput = checkValidInput("\nEnter Number (1-9): ")
  print(f"\nYou selected the Row-{row_index}, Column-{column_index} \nand The Number is {numInput}")
  return rowInput, colInput, numInput

def handle_move_feedback(game):
  if not game.isValueEmpty():
    print("\nThe selected cell is already filled. Please choose an empty cell.")
    return 
  
  if game.checkResult():
    print("\nCorrect Move! The number has been placed in the selected cell.")
    print("\nThe updated Sudoku matrix is:\n")
    print(game)
  else:
    print("\nIncorrect Move! The number does not match the solution for the selected cell.")

def user_details_input() -> tuple[str, str]:
  try:
    display_intro("        ENTER YOUR CREDENTIALS        ")
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    return username, password
  except ValueError as e:
    print("Error is: ", e)

def admin_choice() -> str:
  admin_input = int(input("Enter the selected option (1/2): "))
  # if (admin_input != 1 or 2):
  #   print("Please enter the valid options -> 1 or 2")
    
  if admin_input == 1: 
    return "play"
  elif admin_input == 2: 
    return "update"

def show_admin_menu() -> None:
  print ("\nAdmin you rocks\n\nWhat you want to do?\n1. Play the Game\n2. Update the Game\n")

def show_player_menu() -> None:
  print ("\nPlay like a legend\n")

def admin_mode_input():
  print("\nWhich Mode you want to Update?\n1. Easy\n2. Medium\n3. Hard\n\n")
  admin_input = int(input("Enter the mode you want to update (1 to 3): "))

  if admin_input == 1:
    print("EASY mode selected")
  elif admin_input == 2:
    print("MEDIUM mode selected")
  elif admin_input == 3:
    print("HARD mode selected")

def update_process():
  print("\nUPDATE PROCESS STARTED\n")
  admin_mode_input()