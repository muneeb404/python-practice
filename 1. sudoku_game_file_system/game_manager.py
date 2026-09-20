from sudoku_game import SudokuGame
from helper import (admin_choice, show_player_menu, show_admin_menu, update_process,
                    display_intro, get_matrix_by_level, get_user_input, handle_move_feedback, update_current_matrix)

def player_process():
	show_player_menu()
	try:
		display_intro()
		matrix, solved_matrix = get_matrix_by_level()
		game = SudokuGame(matrix, solved_matrix)
		print(game)

		while game.result_handler():
			row, col, num = get_user_input()
			game.input_handler(row, col, num)
			handle_move_feedback(game)	
			if game.gridMatched():
				print("\n\nCongrats! You Won.\n\n")
	except Exception as e:
		print(f"Error occurs in something: {e}")

def admin_process():
	admin_select = ""
	current_matrix = None
	current_solved = None
	is_matrix_updated = False

	while True:
		show_admin_menu()
		admin_select = admin_choice()

		if admin_select == "update":
			result = update_process()
			if result is None:
				print("Error occurs the update process is failed.") 
				
			current_matrix, current_solved, admin_mode_input = result
			update_current_matrix(current_solved, admin_mode_input)
			is_matrix_updated = True
			print("\nBoard updated successfully! You can now select 'play' to test it.\n")

		elif admin_select == "play":
			try:
				display_intro()
				if(not is_matrix_updated):
					current_matrix, current_solved = get_matrix_by_level()

				game = SudokuGame(current_matrix, current_solved)
				print(game)
				
				while game.result_handler():
					row, col, num = get_user_input()
					game.input_handler(row, col, num)
					handle_move_feedback(game)
					if game.gridMatched():
						print("\n\nCongrats! You Won.\n\n")
			except Exception as e:
				print(f"Error occurs in something: {e}")

		elif admin_select == "exit":
			break
		else:
			print("Invalid choice")

