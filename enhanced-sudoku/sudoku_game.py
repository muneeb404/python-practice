"""Core Sudoku game logic."""

from copy import deepcopy
from enum import Enum

from tabulate import tabulate

from constant import (
    EMPTY_CELL,
    GRID_SIZE,
    MAX_VALUE,
    MIN_VALUE,
    SOLVED_MATRIX_GRID,
)


class MoveResult(Enum):
    """Possible outcomes of a player's move."""

    CORRECT = "correct"
    INCORRECT = "incorrect"
    CELL_FILLED = "cell_filled"


class SudokuGame:
    """Manage the state and rules of one Sudoku game."""

    def __init__(
        self,
        puzzle: list[list[object]],
        solution: list[list[int]],
    ):
        self._matrix = deepcopy(puzzle)
        self._solution = deepcopy(solution)

        self._validate_grid(
            self._matrix,
            allow_empty=True,
        )

        self._validate_grid(
            self._solution,
            allow_empty=False,
        )

    def __str__(self) -> str:
        """Return the Sudoku board as a formatted table."""
        return tabulate(
            self._matrix,
            tablefmt="fancy_grid",
        )

    @property
    def matrix(self) -> list[list[object]]:
        """Return a copy of the current Sudoku board."""
        return deepcopy(self._matrix)

    @property
    def is_complete(self) -> bool:
        """Return True when the Sudoku has been completely solved."""
        return self._matrix == self._solution

    def make_move(
        self,
        row: int,
        col: int,
        value: int,
    ) -> MoveResult:
        """
        Validate and apply a player's move.

        Returns:
            MoveResult.CORRECT:
                The move is correct and was applied.

            MoveResult.INCORRECT:
                The selected number is incorrect.

            MoveResult.CELL_FILLED:
                The selected cell already contains a value.
        """

        self._validate_position(row, col)
        self._validate_value(value)

        if self._matrix[row][col] != EMPTY_CELL:
            return MoveResult.CELL_FILLED

        if value != self._solution[row][col]:
            return MoveResult.INCORRECT

        self._matrix[row][col] = value

        return MoveResult.CORRECT

    @staticmethod
    def _validate_position(
        row: int,
        col: int,
    ) -> None:
        """Validate a zero-based row and column."""
        if not 0 <= row < GRID_SIZE:
            raise ValueError(
                "Row must be between 0 and 8."
            )

        if not 0 <= col < GRID_SIZE:
            raise ValueError(
                "Column must be between 0 and 8."
            )

    @staticmethod
    def _validate_value(value: int) -> None:
        """Validate a Sudoku number."""
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"Value must be between "
                f"{MIN_VALUE} and {MAX_VALUE}."
            )

    @staticmethod
    def _validate_grid(
        grid: list[list[object]],
        *,
        allow_empty: bool,
    ) -> None:
        """Validate that a grid has the correct Sudoku structure."""

        if len(grid) != GRID_SIZE:
            raise ValueError(
                "Sudoku grid must contain exactly 9 rows."
            )

        if any(len(row) != GRID_SIZE for row in grid):
            raise ValueError(
                "Every Sudoku row must contain exactly 9 values."
            )

        allowed_values = set(
            range(MIN_VALUE, MAX_VALUE + 1)
        )

        if allow_empty:
            allowed_values.add(EMPTY_CELL)

        if any(
            value not in allowed_values
            for row in grid
            for value in row
        ):
            raise ValueError(
                "Sudoku grid contains an invalid value."
            )


def create_game(
    puzzle: list[list[object]],
) -> SudokuGame:
    """Create a Sudoku game using the standard solution."""

    return SudokuGame(
        puzzle,
        SOLVED_MATRIX_GRID,
    )