"""Application entry point for the Sudoku game."""

from helper import (
    display_intro,
    get_game_level,
    get_puzzle,
    get_user_move,
    handle_move_feedback,
)
from sudoku_game import create_game


def main() -> None:
    """Run the Sudoku game."""

    display_intro()

    level = get_game_level()

    game = create_game(
        get_puzzle(level)
    )

    print(game)

    while not game.is_complete:
        row, col, value = get_user_move()

        handle_move_feedback(
            game,
            row,
            col,
            value,
        )

    print(
        "\n\nCongrats! You Won.\n"
    )


if __name__ == "__main__":
    main()