"""Console input/output helpers for the Sudoku application."""

from constant import (
    LEVEL_NAMES,
    MAX_VALUE,
    MIN_VALUE,
    PUZZLES,
)
from sudoku_game import MoveResult, SudokuGame


def display_intro() -> None:
    """Display the application welcome message."""

    line = "-" * 38
    stars = "*" * 38

    print(
        f"\n{line}\n"
        f"{stars}\n\n"
        "        WELCOME TO SUDOKU GAME        "
        f"\n\n{stars}\n"
        f"{line}\n"
    )


def get_game_level() -> int:
    """Prompt the user to select a Sudoku difficulty level."""

    print("\nSelect Game Level:\n")

    for level, name in LEVEL_NAMES.items():
        print(f"{level}. {name}")

    return get_valid_input(
        "\nEnter your choice (1-3): ",
        1,
        3,
    )


def get_puzzle(level: int) -> list[list[object]]:
    """Return the puzzle associated with a difficulty level."""

    try:
        return PUZZLES[level]

    except KeyError as exc:
        raise ValueError(
            f"Unsupported game level: {level}"
        ) from exc


def get_valid_input(
    prompt: str,
    min_value: int = MIN_VALUE,
    max_value: int = MAX_VALUE,
) -> int:
    """Read an integer within the supplied range."""

    while True:
        try:
            value = int(input(prompt))

        except ValueError:
            print(
                "\nInvalid input! "
                "Please enter a valid number."
            )
            continue

        if min_value <= value <= max_value:
            return value

        print(
            f"\nInvalid input! "
            f"Please enter a value between "
            f"{min_value} and {max_value}."
        )


def get_user_move() -> tuple[int, int, int]:
    """Read the row, column, and number from the user."""

    row = get_valid_input(
        "\nEnter Row (1-9): "
    ) - 1

    col = get_valid_input(
        "\nEnter Column (1-9): "
    ) - 1

    value = get_valid_input(
        "\nEnter Number (1-9): "
    )

    print(
        f"\nYou selected Row-{row + 1}, "
        f"Column-{col + 1} "
        f"and the Number is {value}"
    )

    return row, col, value


def handle_move_feedback(
    game: SudokuGame,
    row: int,
    col: int,
    value: int,
) -> None:
    """Apply a move and display appropriate feedback."""

    result = game.make_move(
        row,
        col,
        value,
    )

    messages = {
        MoveResult.CELL_FILLED: (
            "\nThe selected cell is already filled. "
            "Please choose an empty cell."
        ),
        MoveResult.INCORRECT: (
            "\nIncorrect Move! "
            "The number does not match "
            "the solution for the selected cell."
        ),
        MoveResult.CORRECT: (
            "\nCorrect Move! "
            "The number has been placed "
            "in the selected cell."
        ),
    }

    print(messages[result])

    if result is MoveResult.CORRECT:
        print(
            "\nThe updated Sudoku matrix is:\n"
        )
        print(game)