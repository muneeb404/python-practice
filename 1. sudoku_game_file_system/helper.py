from constants import (MIN_VALUE, MAX_VALUE, WELCOME_MSG, EMPTY_SPACES_FOR_EASY, EMPTY_SPACES_FOR_MEDIUM, EMPTY_SPACES_FOR_HARD)
import os
import random
import csv

def remove_random_spaces(grid, empty_cells=40):
  cells = [(r, c) for r in range(9) for c in range(9)]

  random.shuffle(cells)

  for i in range(empty_cells):
    r, c = cells[i]
    grid[r][c] = " "

  return grid

def get_file_matrix(path) -> list[list[int]]:
  matrix = []
  with open(path, "r") as f:
      for line in f:
          row = line.strip().split(',')
          row = [int(num) for num in row if num.strip()]
          if row: 
              matrix.append(row)

  return matrix

def get_current_matrix(mode):
  if mode == "easy":
    matrix = get_file_matrix("1. sudoku_game_file_system/games/current/current_easy.csv")
    return matrix
  elif mode == "medium":
    matrix = get_file_matrix("1. sudoku_game_file_system/games/current/current_medium.csv")
    return matrix
  elif mode == "hard":
    matrix = get_file_matrix("1. sudoku_game_file_system/games/current/current_hard.csv")
    return matrix
  else:
    print("ERRRORRRORRORR")

EASY_MATRIX_GRID = remove_random_spaces(get_current_matrix("easy"), EMPTY_SPACES_FOR_EASY)
MEDIUM_MATRIX_GRID = remove_random_spaces(get_current_matrix("medium"), EMPTY_SPACES_FOR_MEDIUM)
HARD_MATRIX_GRID = remove_random_spaces(get_current_matrix("hard"), EMPTY_SPACES_FOR_HARD)

SOLVED_EASY_MATRIX_GRID = get_current_matrix("easy")
SOLVED_MEDIUM_MATRIX_GRID = get_current_matrix("medium")
SOLVED_HARD_MATRIX_GRID = get_current_matrix("hard") 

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
    return EASY_MATRIX_GRID, SOLVED_EASY_MATRIX_GRID
  elif level == 2:
    return MEDIUM_MATRIX_GRID, SOLVED_MEDIUM_MATRIX_GRID
  elif level == 3:
    return HARD_MATRIX_GRID, SOLVED_HARD_MATRIX_GRID
  else:
    return EASY_MATRIX_GRID

def check_valid_input(inputText, minValue = MIN_VALUE, maxValue = MAX_VALUE):
  while True:
    try:
      userValue = int(input(inputText))
      if minValue <= userValue <= maxValue:
        return userValue
      print(f"\nInvalid input! Please add a valid input between {MIN_VALUE} to {MAX_VALUE} number")
    except ValueError: 
      print(f"\nInvalid input! Please enter a valid number between {MIN_VALUE} and {MAX_VALUE}.")

def get_user_input() -> tuple[int, int, int]:
  row_index    = check_valid_input("\nEnter Row (1-9): ")
  column_index = check_valid_input("\nEnter Column (1-9): ")
  rowInput = row_index - 1
  colInput = column_index - 1

  numInput = check_valid_input("\nEnter Number (1-9): ")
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
  elif admin_input == 3: 
    return "exit"

def show_admin_menu() -> None:
  print ("\nAdmin you rocks\n\nWhat you want to do?\n1. Play the Game\n2. Update the Game\n3. Exit")

def show_player_menu() -> None:
  print ("\nPlay like a legend\n")

def update_process():
  print("\nUPDATE PROCESS STARTED\n")
  print("\nWhich Mode you want to Update?\n1. Easy\n2. Medium\n3. Hard\n\n")
  try:
    admin_mode_input = int(input("Enter the mode you want to update (1 to 3): "))
  except ValueError as e:
    print(e)

  folder_map = {
    1: "1. sudoku_game_file_system/games/easy",
    2: "1. sudoku_game_file_system/games/medium",
    3: "1. sudoku_game_file_system/games/hard"
  }
  target_folder = folder_map[admin_mode_input]

  if not os.path.exists(target_folder):
    print(f"FOLDER NOT EXISTS {target_folder}")
    return None
    
  files_list = [f for f in os.listdir(target_folder) if f.endswith(".csv")]

  print("files list are : ", files_list)

  for i, items in enumerate(files_list, start=1):
    print(f"{i}. {items}")

  try:
    admin_file_input = int(input("Enter the File Number you want to update with current: "))
  except ValueError as e:
    print(e)
  
  if 1 <= admin_file_input <= len(files_list):
    selected_files = files_list[admin_file_input - 1]
    final_path = os.path.join(target_folder, selected_files)
    
    matrix = get_file_matrix(final_path)

    return matrix, admin_mode_input
  else:
      return

def update_current_matrix(matrix, admin_mode_input):
  try:
    if admin_mode_input == 1:
      with open('1. sudoku_game_file_system/games/current/current_easy.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(matrix)  
      print("PROCESS OF UPDATING THE EASY MATRIX COMPLETED")

    elif admin_mode_input == 2:
      with open('1. sudoku_game_file_system/games/current/current_medium.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(matrix)  
      print("PROCESS OF UPDATING THE MEDIUM MATRIX COMPLETED")

    elif admin_mode_input == 3:
      with open('1. sudoku_game_file_system/games/current/current_hard.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(matrix)  
      print("PROCESS OF UPDATING THE HARD MATRIX COMPLETED")
      
  except Exception as e:
    print(f"Error is: {e}")