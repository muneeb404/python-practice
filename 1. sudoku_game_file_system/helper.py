from constants import (MIN_VALUE, MAX_VALUE, WELCOME_MSG, EMPTY_SPACES_FOR_EASY, EMPTY_SPACES_FOR_MEDIUM, EMPTY_SPACES_FOR_HARD)
import os
import random
import csv
from sudoku_validator import is_valid_sudoku_solution
import readchar
import subprocess
from tabulate import tabulate

# for automatically input
def input_auto_enter(input_string):
    print(input_string, end="", flush=True)
    while True:
        key = readchar.readkey()
        if key.isdigit():
            print(key)
            number = int(key)
            return number

# for making empty spaces in solved matrix
def remove_random_spaces(grid, empty_cells=40):
    try: 
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        for i in range(empty_cells):
            r, c = cells[i]
            grid[r][c] = " "
        return grid
    except Exception as e:
        print(f"\n\n[WARNING]: The Matrix is not VALID. Found internal error on matrix validation. Error is: {e}")
  
# for fetching the matrix from csv file path
def get_file_matrix(path) -> list[list[int]]:
    matrix = []
    with open(path, "r") as f:
        for line in f:
            row = line.strip().split(',')
            row = [int(num) for num in row if num.strip()]
            if row: 
                matrix.append(row)
    return matrix

# 
def matrix_handler(mode):
	file_map = {
        "easy": "1. sudoku_game_file_system/games/current/current_easy.csv",
        "medium": "1. sudoku_game_file_system/games/current/current_medium.csv",
        "hard": "1. sudoku_game_file_system/games/current/current_hard.csv"
    }
	empty_map = {
        "easy": EMPTY_SPACES_FOR_EASY,
        "medium": EMPTY_SPACES_FOR_MEDIUM,
        "hard": EMPTY_SPACES_FOR_HARD
    }
	try:
		matrix = get_file_matrix(file_map[mode])
		# print(tabulate(matrix, tablefmt="fancy_grid" ))
		if(not is_valid_sudoku_solution(matrix)):
			raise ValueError(f"MATRIX NOT VALID. this {mode} matrix is not valid.") 

		solved_matrix = [row[:] for row in matrix]
		matrix_with_spaces = remove_random_spaces([row[:] for row in matrix], empty_map[mode])
		# print(tabulate(solved_matrix, tablefmt="fancy_grid" ))

		return matrix_with_spaces, solved_matrix
	except Exception as e:
		print(f"The Easy level Matrix is not VALID. Found internal error on matrix validation. Error is: {e}")
	


# EASY_MATRIX_GRID = remove_random_spaces(matrix_handler("easy"), EMPTY_SPACES_FOR_EASY)
# MEDIUM_MATRIX_GRID = remove_random_spaces(matrix_handler("medium"), EMPTY_SPACES_FOR_MEDIUM)
# HARD_MATRIX_GRID = remove_random_spaces(matrix_handler("hard"), EMPTY_SPACES_FOR_HARD)

# SOLVED_EASY_MATRIX_GRID = matrix_handler("easy")
# SOLVED_MEDIUM_MATRIX_GRID = matrix_handler("medium")
# SOLVED_HARD_MATRIX_GRID = matrix_handler("hard")

# for display the introductory msg
def display_intro(inner_text = WELCOME_MSG) -> None:
	dashLine = "-" * 38
	starLine = "*" * 38
	introStr = f"\n{dashLine}\n{starLine}\n\n{inner_text}\n\n{starLine}\n{dashLine}\n"
	print(introStr)

# for get the game difficulty level
def get_game_level() -> int:
	print("\nSelect Game Level:\n")
	print("1. Easy")
	print("2. Medium")
	print("3. Hard")
	while True:
		try:
			level = input_auto_enter("\nEnter your choice (1-3): ")
			if level in [1, 2, 3]:
				return level
			else:
				print("Invalid input! Please select a valid option (1-3).")
		except ValueError:
			print("Invalid input! Please enter a valid number.")

# 
def get_matrix_by_level() -> list[list[int]] | None:
	level = get_game_level()

	print("\033[H\033[J", end="")

	if level == 1:
		matrix, solved_matrix = matrix_handler("easy")
		return matrix, solved_matrix
	elif level == 2:
		matrix, solved_matrix = matrix_handler("medium")
		return matrix, solved_matrix
	elif level == 3:
		matrix, solved_matrix = matrix_handler("hard")
		return matrix, solved_matrix
	raise 

def check_valid_input(inputText, minValue = MIN_VALUE, maxValue = MAX_VALUE):
	while True:
		try:
			userValue = input_auto_enter(inputText)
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

	print("\033[H\033[J", end="")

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

		print("\033[H\033[J", end="")

		return username, password
	except ValueError as e:
		print("Error is: ", e)

def admin_choice() -> str:
	try:
		admin_input = check_valid_input("Enter the selected option (1/2/3): ", 1, 3)

		print("\033[H\033[J", end="") 

		if admin_input == 1: 
			return "play"
		elif admin_input == 2: 
			return "update"
		elif admin_input == 3: 
			return "exit"
		else:
			print("Invalid input.")

	except Exception as e:
		print("Some Error occurs: ",e)
		return

def show_admin_menu() -> None:
	print ("\nAdmin you rocks\n\nWhat you want to do?\n1. Play the Game\n2. Update the Game\n3. Exit")

def show_player_menu() -> None:
	print ("\nPlay like a legend\n")

def update_process():
	print("\nUPDATE PROCESS STARTED\n")
	print("\nWhich Mode you want to Update?\n1. Easy\n2. Medium\n3. Hard\n\n")
	try:
		admin_mode_input = check_valid_input("Enter the mode you want to update (1/2/3): ", 1, 3)
	except ValueError as e:
		print("Error in admin mode input: ", e)

	folder_map = {
	1: "1. sudoku_game_file_system/games/easy",
	2: "1. sudoku_game_file_system/games/medium",
	3: "1. sudoku_game_file_system/games/hard"
	}
	empty_map = {
	1: EMPTY_SPACES_FOR_EASY,
	2: EMPTY_SPACES_FOR_MEDIUM,
	3: EMPTY_SPACES_FOR_HARD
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
		admin_file_input = check_valid_input("Enter the File Number you want to update with current: ", 1, 9)
	except ValueError as e:
		print("Error is: ",e)

	if 1 <= admin_file_input <= len(files_list):
		selected_files = files_list[admin_file_input - 1]
		final_path = os.path.join(target_folder, selected_files)

		solved_matrix = get_file_matrix(final_path)

		if not is_valid_sudoku_solution(solved_matrix):
			print(f"\n[ERROR]: '{selected_files}' is not valid Sudoku. Update cancelled")
			return None
		
		puzzle_matrix = remove_random_spaces([row[:] for row in solved_matrix], empty_map[admin_mode_input])

		return puzzle_matrix, solved_matrix, admin_mode_input
	else:
		return

def update_current_matrix(solved_matrix, admin_mode_input):
	try:
		if admin_mode_input == 1:
			with open('1. sudoku_game_file_system/games/current/current_easy.csv', 'w', newline='') as f:
				writer = csv.writer(f)
				writer.writerows(solved_matrix)
				print("\nPROCESS OF UPDATING THE EASY MATRIX COMPLETED")

		elif admin_mode_input == 2:
			with open('1. sudoku_game_file_system/games/current/current_medium.csv', 'w', newline='') as f:
				writer = csv.writer(f)
				writer.writerows(solved_matrix)
				print("\nPROCESS OF UPDATING THE MEDIUM MATRIX COMPLETED")

		elif admin_mode_input == 3:
			with open('1. sudoku_game_file_system/games/current/current_hard.csv', 'w', newline='') as f:
				writer = csv.writer(f)
				writer.writerows(solved_matrix)
				print("\nPROCESS OF UPDATING THE HARD MATRIX COMPLETED")

	except Exception as e:
		print(f"Error is: {e}")
