# Python Code Quality & Best Practices

## Lessons from My Sudoku Project

> Goal: Move from writing code that simply works to writing code that is clean, readable, maintainable, testable, and closer to industry standards.

---

# 1. First: What I Did Well

Before focusing on mistakes, I should understand what I already did correctly.

## 1.1 I separated my project into multiple files

I did not put the entire project inside one Python file.

I created:

```text
constant.py
helper.py
sudoku_game.py
main.py
```

This is a good starting point because different parts of the application have different responsibilities.

My `main.py` controls the application flow, while `SudokuGame` contains the game-related logic. `helper.py` handles input/output functionality.

### Lesson

When a project grows, avoid putting everything into one file.

Think:

```text
What responsibility does this code have?
```

Then group related code together.

---

# 2. I Created a Class for the Game

I used:

```python
class SudokuGame:
```

This was a good decision.

I understood that a Sudoku game has:

* data
* state
* behavior

For example, the game stores the current matrix and solved matrix and provides methods to interact with them.

This is a good introduction to Object-Oriented Programming.

### Lesson

Use a class when an object has:

```text
State + Behavior
```

For example:

```text
SudokuGame
    State:
        board
        solution

    Behavior:
        make_move()
        is_complete()
```

---

# 3. I Used Private Attributes

I used double underscores:

```python
self.__matrix
self.__solvedMatrix
self.__rowInput
self.__colInput
self.__numInput
```

This shows that I understood the idea of encapsulating internal object data.

The intention was good.

However, I overused getters and setters.

More on that later.

---

# 4. I Used Functions Instead of Repeating Code

I created reusable functions such as:

```python
displayIntro()
gameLevel()
checkValidInput()
getUserInput()
handleMoveFeedback()
```

This is much better than writing all of the input logic repeatedly.

For example, `checkValidInput()` centralizes the validation of numeric input.

### Lesson

If I find myself writing the same logic more than once, I should consider creating a function.

---

# 5. I Used Input Validation

I handled invalid input with:

```python
try:
    userValue = int(input(inputText))
except ValueError:
```

This is good.

A user entering:

```text
abc
```

should not crash the application.

Instead, the program asks for valid input again.

### Lesson

User input should always be treated as untrusted.

Validate:

```text
type
range
format
business rules
```

---

# 6. I Used `if __name__ == "__main__"`

I used:

```python
if __name__ == '__main__':
    main()
```

This is a very good Python practice.

It allows the file to be:

1. executed directly
2. imported without automatically starting the application

My original `main.py` already used this pattern.

Keep using this in future Python projects.

---

# 7. I Used a Separate Entry Point

I made `main.py` responsible for starting the application.

That is a good architecture.

The entry point should ideally answer:

```text
What should happen when the application starts?
```

rather than containing every implementation detail.

---

# 8. I Used a Third-Party Library Appropriately

I used:

```python
from tabulate import tabulate
```

to display the Sudoku board.

This is a good example of using a library instead of manually building a complicated table formatter.

### Lesson

Don't reinvent everything.

Before writing complicated functionality, ask:

```text
Does a reliable library already solve this?
```

---

# 9. Main Problems in My Original Code

Now the important part.

These aren't signs that I am a bad programmer.

They are exactly the kinds of things I should learn from after completing my first projects.

---

# 10. Bad Practice: `import *`

I used:

```python
from constant import *
from helper import *
```

This is one of the biggest things I should stop doing.

For example, my original files contain wildcard imports.

## Why is it bad?

Imagine:

```python
from constant import *
```

I cannot immediately see which names are being imported.

It can also create naming conflicts.

For example:

```python
from module_a import *
from module_b import *
```

Both modules could contain:

```python
config
```

Which `config` am I using?

It becomes difficult to know.

## Better

Use explicit imports:

```python
from constant import EASY_MATRIX_GRID
from constant import SOLVED_MATRIX_GRID
```

Or:

```python
import constant
```

Then:

```python
constant.EASY_MATRIX_GRID
```

### Rule

Avoid:

```python
from module import *
```

in professional Python code.

---

# 11. Bad Practice: Inconsistent Naming

My original code used names like:

```python
displayIntro()
gameLevel()
checkLevel()
checkValidInput()
getUserInput()
handleMoveFeedback()
```

Python convention recommends `snake_case` for functions and variables.

Better:

```python
display_intro()
get_game_level()
get_valid_input()
get_user_move()
handle_move_feedback()
```

## General Python naming convention

### Variables

```python
user_name
game_level
row_index
```

### Functions

```python
get_user_input()
validate_input()
calculate_total()
```

### Classes

```python
SudokuGame
UserAccount
PaymentService
```

### Constants

```python
MAX_VALUE
GRID_SIZE
EMPTY_CELL
```

---

# 12. Bad Practice: Too Many Getters and Setters

My original class had:

```python
getRowInput()
setRowInput()

getColInput()
setColInput()

getNumInput()
setNumInput()
```

These methods simply got and set values.

This creates unnecessary code.

I was treating temporary user input as if it were permanent state belonging to the Sudoku game.

Instead of:

```python
game.setRowInput(row)
game.setColInput(col)
game.setNumInput(num)

game.checkResult()
```

I can simply do:

```python
game.make_move(row, col, value)
```

### Important lesson

Don't create getters/setters just because:

> "I am using OOP, so I need getters and setters."

Create them when they provide actual value.

---

# 13. Bad Practice: Storing Temporary Input Inside the Game Object

My original `SudokuGame` stored:

```python
self.__rowInput
self.__colInput
self.__numInput
```

But these values only represented the user's current move.

They don't really describe the state of the Sudoku game.

The actual game state is:

```text
board
solution
```

The move is an action:

```text
row + column + value
```

Therefore it is cleaner to pass the move directly:

```python
game.make_move(row, col, value)
```

### General lesson

Ask:

> Does this data belong to the object, or is it just input being passed to an operation?

This question will improve my OOP design significantly.

---

# 14. Bad Practice: `if/elif` When a Dictionary Is Better

My original difficulty selection contained:

```python
if level == 1:
    return EASY_MATRIX_GRID
elif level == 2:
    return MEDIUM_MATRIX_GRID
elif level == 3:
    return HARD_MATRIX_GRID
```

This works.

But when mapping values to other values, a dictionary is often cleaner.

Example:

```python
PUZZLES = {
    1: EASY_MATRIX_GRID,
    2: MEDIUM_MATRIX_GRID,
    3: HARD_MATRIX_GRID,
}
```

Then:

```python
return PUZZLES[level]
```

### Lesson

Use:

```python
if/elif
```

when you are making decisions.

Use:

```python
dict
```

when you are primarily doing a mapping.

---

# 15. Bad Practice: Unnecessary `else` After a Return

Code like:

```python
if condition:
    return something
else:
    return anotherthing
```

can often become:

```python
if condition:
    return something

return anotherthing
```

The second branch is already implied.

This reduces nesting.

### General principle

Avoid unnecessary indentation when the function can exit early.

This is called using **guard clauses / early returns**.

---

# 16. Bad Practice: Boolean Code That Is More Complicated Than Necessary

My original code contained patterns like:

```python
if condition:
    return True

return False
```

This can usually become:

```python
return condition
```

For example:

```python
def is_value_empty(self):
    return self.__matrix[self.__rowInput][self.__colInput] == " "
```

### Lesson

Don't write more code than the logic requires.

But don't sacrifice readability just to make the code shorter.

The goal is:

```text
Simple + readable
```

not:

```text
As short as possible
```

---

# 17. Bad Practice: Using `" "` as a Magic Value Everywhere

My Sudoku uses:

```python
" "
```

to represent an empty cell.

This works, but `" "` is a **magic value** when used throughout the application.

A better approach is:

```python
EMPTY_CELL = " "
```

Then:

```python
if cell == EMPTY_CELL:
```

This makes the code self-explanatory.

### Why?

Compare:

```python
if cell == " ":
```

with:

```python
if cell == EMPTY_CELL:
```

The second version tells me exactly what `" "` means.

---

# 18. Better Practice: Centralize Constants

I created:

```python
EMPTY_CELL
GRID_SIZE
MIN_VALUE
MAX_VALUE
```

This is much better than scattering values such as:

```python
9
1
" "
```

throughout the project.

For example:

```python
if 1 <= value <= 9:
```

is less descriptive than:

```python
if MIN_VALUE <= value <= MAX_VALUE:
```

### Lesson

If a value has a meaningful name, give it one.

---

# 19. Bad Practice: Mutable Shared Data

My puzzle matrices are lists:

```python
EASY_MATRIX_GRID = [...]
```

Lists are mutable.

If I accidentally modify one directly:

```python
EASY_MATRIX_GRID[0][0] = 9
```

then the original puzzle has changed.

That could create difficult bugs.

A safer approach is to create a copy when starting a game:

```python
self._matrix = deepcopy(puzzle)
```

This prevents the game from modifying the original puzzle definition.

### Lesson

Be careful when passing mutable objects such as:

```python
list
dict
set
```

between different parts of an application.

---

# 20. Better Practice: Type Hints

My original code had almost no type hints.

For example:

```python
def getUserInput():
```

A better version is:

```python
def get_user_move() -> tuple[int, int, int]:
```

This tells me:

```text
Function returns:
(row, column, number)
```

Type hints improve:

* readability
* IDE support
* autocomplete
* static analysis
* maintainability

### Use type hints in future projects

Example:

```python
def calculate_total(
    price: float,
    quantity: int
) -> float:
    return price * quantity
```

---

# 21. Better Practice: Docstrings

Functions should explain what they do when the purpose isn't immediately obvious.

Example:

```python
def get_game_level() -> int:
    """Prompt the user to select a Sudoku difficulty level."""
```

Docstrings are especially useful for:

* public functions
* classes
* important methods
* reusable modules

Don't write meaningless docstrings like:

```python
"""This is a function."""
```

The documentation should provide useful information.

---

# 22. Better Practice: Use Enums for Meaningful States

Instead of returning:

```python
True
False
```

from a complicated operation, I can return meaningful states.

For example:

```python
class MoveResult(Enum):
    CORRECT = "correct"
    INCORRECT = "incorrect"
    CELL_FILLED = "cell_filled"
```

Then:

```python
result = game.make_move(row, col, value)
```

The result tells me exactly what happened.

This is much clearer than:

```python
if result:
```

when multiple outcomes are possible.

### General lesson

If an operation can have multiple meaningful states, consider:

```python
Enum
```

instead of ambiguous booleans.

---

# 23. Better Practice: Separate Business Logic from UI

This is one of the most important lessons from this project.

The Sudoku game rules should not depend on:

```python
input()
print()
```

The game logic should be able to work even if I later build:

```text
CLI
Web app
Desktop GUI
Mobile app
REST API
```

For example:

```python
game.make_move(row, col, value)
```

should not care whether the request came from:

```text
terminal
browser
mobile app
```

### Architecture

```text
UI
 |
 v
Game/Application Layer
 |
 v
Business Logic
 |
 v
Data
```

This separation becomes extremely important in larger applications.

---

# 24. Don't Mix Responsibilities

A function should ideally have one clear responsibility.

Bad:

```python
def process_user():
    # gets input
    # validates database
    # calculates price
    # sends email
    # prints output
```

This becomes difficult to maintain.

Better:

```python
get_user_input()

validate_user()

calculate_price()

send_email()

display_result()
```

This is related to the **Single Responsibility Principle**.

---

# 25. Keep `main.py` Simple

A good `main.py` should look almost like a story:

```python
def main():
    display_intro()

    level = get_game_level()

    game = create_game(
        get_puzzle(level)
    )

    while not game.is_complete:
        move = get_user_move()
        handle_move_feedback(game, *move)

    display_winner()
```

When I read it, I should immediately understand the application's flow.

### Rule

`main.py` should orchestrate.

It should not contain every implementation detail.

---

# 26. Avoid Overengineering

There is another important lesson.

Industry-standard code does NOT mean:

> Make everything into a class.

It also does NOT mean:

> Add 20 files because large projects have many files.

Good engineering means using the simplest architecture that correctly solves the problem.

For a small Sudoku CLI application, I don't need:

```text
15 classes
20 interfaces
10 design patterns
database
dependency injection framework
```

That would be overengineering.

### Remember

```text
Simple project → simple architecture

Complex project → architecture that handles the complexity
```

---

# 27. Comments vs Clean Code

Don't write comments explaining obvious code.

Bad:

```python
# Add one to the row
row += 1
```

The code already explains itself.

Better comments explain **why**, not **what**.

Example:

```python
# Convert the user's 1-based input into Python's 0-based index.
row -= 1
```

### Rule

Comments should explain things that are not obvious from the code itself.

---

# 28. Use Meaningful Names

Compare:

```python
x
y
z
```

with:

```python
row
column
value
```

The second version is much easier to understand.

Instead of:

```python
data
result
temp
```

try to ask:

> What exactly is this?

Maybe:

```python
sudoku_grid
move_result
user_input
```

### Naming is part of documentation.

Good names reduce the need for comments.

---

# 29. Don't Optimize Too Early

As a beginner, my priority should not be:

> "How can I make this code extremely fast?"

My priority should be:

```text
Correct
↓
Readable
↓
Maintainable
↓
Testable
↓
Efficient
```

Performance matters, but premature optimization can make code unnecessarily complicated.

---

# 30. Start Writing Tests

One major thing missing from my original project is automated testing.

I should start learning:

```python
pytest
```

or Python's built-in:

```python
unittest
```

For example:

```python
def test_correct_move():
    game = create_game(puzzle)

    result = game.make_move(0, 0, 8)

    assert result is MoveResult.CORRECT
```

Testing teaches me something very important:

> Code should be written so that its behavior can be verified independently.

This is one reason separating business logic from input/output is valuable.

---

# 31. Learn Exceptions Properly

I already used:

```python
try:
    ...
except ValueError:
```

which is good.

But I should learn the difference between:

```python
try
except
else
finally
raise
```

And avoid:

```python
except Exception:
```

unless I have a specific reason.

Also avoid:

```python
except:
```

because it catches almost everything and can hide serious problems.

Prefer catching the specific exception:

```python
except ValueError:
```

---

# 32. Don't Hide Errors

Bad:

```python
try:
    something()
except:
    pass
```

This makes bugs disappear.

The application may continue running while something is actually broken.

Better:

```python
try:
    something()
except ValueError as error:
    print(error)
```

Or allow unexpected errors to surface during development.

### Lesson

Errors are information.

Don't automatically hide them.

---

# 33. Learn Python Formatting Standards

I should become comfortable with **PEP 8** and standard Python style.

Important habits include:

* `snake_case` for functions/variables
* `PascalCase` for classes
* `UPPER_CASE` for constants
* consistent indentation
* reasonable line length
* blank lines between logical sections
* imports at the top
* clear naming

I should eventually learn tools such as:

```text
Black
Ruff
isort
Pyright / mypy
pytest
```

I don't need all of them immediately.

But these tools are worth learning as my projects become larger.

---

# 34. Learn Git Alongside Coding

For future projects, I should use Git from the beginning.

A basic workflow:

```bash
git init

git add .

git commit -m "Initial project setup"
```

Then as I work:

```bash
git add .
git commit -m "Add Sudoku move validation"
```

Good commit messages explain the change.

Avoid:

```text
update
changes
fix
done
```

Prefer:

```text
Add difficulty selection
Fix Sudoku move validation
Refactor game state management
Add input validation
```

---

# 35. Create a README

Every project I build should ideally have:

```text
README.md
```

A basic README should contain:

```text
Project name
Description
Features
Technologies
Installation
How to run
Usage
Project structure
Future improvements
```

For example:

```markdown
# Sudoku Game

A command-line Sudoku game built with Python.

## Features

- Easy, Medium, and Hard levels
- User input validation
- Move validation
- Console-based Sudoku board

## Installation

pip install -r requirements.txt

## Run

python main.py
```

This is an important professional habit.

---

# 36. Use a Virtual Environment

For Python projects, I should learn to create a virtual environment:

```bash
python -m venv .venv
```

Activate it and install dependencies inside it.

For example:

```bash
pip install tabulate
```

Then save dependencies:

```bash
pip freeze > requirements.txt
```

This makes it easier for someone else to reproduce my project.

---

# 37. Recommended Project Structure

For a small project:

```text
sudoku/
│
├── main.py
├── constant.py
├── helper.py
├── sudoku_game.py
├── requirements.txt
├── README.md
└── tests/
    └── test_sudoku_game.py
```

For a larger application, I can eventually move toward:

```text
sudoku/
│
├── app/
│   ├── __init__.py
│   ├── game.py
│   ├── models.py
│   └── services.py
│
├── tests/
│   ├── test_game.py
│   └── test_services.py
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

But I should not use the second structure for every tiny project.

---

# 38. My New Coding Checklist

Before considering a project finished, I should ask myself:

## Code Quality

* [ ] Are my functions small and focused?
* [ ] Are my variable names meaningful?
* [ ] Am I using `snake_case` correctly?
* [ ] Did I avoid `import *`?
* [ ] Did I remove unnecessary duplication?
* [ ] Did I avoid unnecessary getters/setters?
* [ ] Did I avoid unnecessary `if/elif` chains?
* [ ] Did I avoid magic numbers/strings?
* [ ] Did I use constants where appropriate?
* [ ] Did I add type hints?
* [ ] Did I add useful docstrings?

## OOP

* [ ] Does each class represent a meaningful object?
* [ ] Does the class own the state it should own?
* [ ] Are responsibilities separated?
* [ ] Am I using classes because they make sense, rather than just because I learned OOP?
* [ ] Are methods operating on the object's actual state?

## Error Handling

* [ ] Is user input validated?
* [ ] Am I catching specific exceptions?
* [ ] Am I accidentally hiding errors?
* [ ] Do invalid inputs fail gracefully?

## Testing

* [ ] Did I test the important logic?
* [ ] Can I test the business logic without user input?
* [ ] Do tests cover both success and failure cases?

## Project Structure

* [ ] Is `main.py` easy to understand?
* [ ] Is the README present?
* [ ] Is `requirements.txt` present when needed?
* [ ] Is `.gitignore` present?
* [ ] Am I using a virtual environment?
* [ ] Are my Git commits meaningful?

---

# 39. The Most Important Mindset Change

The biggest improvement I need to make is changing the question I ask while coding.

Don't only ask:

> "Does this code work?"

Start asking:

> "Can another developer understand this code?"

Then:

> "Can I easily change this code later?"

Then:

> "Can I test this code independently?"

Then:

> "Does each part have a clear responsibility?"

Then:

> "Am I making this more complicated than necessary?"

These questions gradually turn beginner code into professional-quality code.

---

# 40. My Learning Progression

I should not try to learn every software-engineering concept at once.

A good progression is:

```text
Python Fundamentals
        ↓
Clean Python
        ↓
Functions & Modules
        ↓
OOP
        ↓
Error Handling
        ↓
Type Hints
        ↓
Testing
        ↓
Git & GitHub
        ↓
Virtual Environments
        ↓
Project Structure
        ↓
Design Principles
        ↓
SOLID
        ↓
Design Patterns
        ↓
Architecture
```

I should master the basics before jumping into advanced architecture.

---

# 41. What I Should Focus on in My Next Project

For my next Python project, I should deliberately practice these:

### 1. Clean naming

Use:

```python
get_user()
calculate_total()
validate_input()
```

instead of unclear names.

### 2. Type hints

```python
def calculate_total(price: float, quantity: int) -> float:
```

### 3. Small functions

Each function should have one clear purpose.

### 4. Classes only when appropriate

Don't force everything into classes.

### 5. Separate responsibilities

Keep:

```text
UI
Business Logic
Data
```

separate where it makes sense.

### 6. Exception handling

Handle expected errors without hiding unexpected ones.

### 7. Tests

Write tests for important logic.

### 8. Git

Commit changes regularly with meaningful messages.

### 9. README

Document the project.

### 10. Refactoring

After the project works, spend time asking:

> "How can I make this code cleaner?"

---

# 42. Final Review of My Sudoku Project

## Good things I did

```text
✓ Used Python functions
✓ Used a class
✓ Used encapsulation
✓ Split the project into files
✓ Used input validation
✓ Used try/except
✓ Used a third-party library
✓ Used a main entry point
✓ Used a solved matrix
✓ Implemented game state
✓ Implemented a working game loop
```

## Things I should improve

```text
✗ Wildcard imports
✗ Inconsistent naming
✗ Too many unnecessary getters/setters
✗ Temporary user input stored inside the game object
✗ Some unnecessary if/else logic
✗ Magic values such as " "
✗ Almost no type hints
✗ No automated tests
✗ Limited documentation
✗ Business logic and UI were more coupled than necessary
```

## What I learned from the refactoring

The goal isn't:

```text
Write more code
```

The goal is:

```text
Write clearer code.
```

And not:

```text
Use more OOP.
```

The goal is:

```text
Use the right abstraction for the problem.
```

And not:

```text
Make everything shorter.
```

The goal is:

```text
Make the code easier to understand and maintain.
```

---

# 43. My Personal Rule for Future Projects

Before writing code:

```text
Understand the problem
        ↓
Break the problem into responsibilities
        ↓
Design the basic structure
        ↓
Write simple code
        ↓
Make it work
        ↓
Test it
        ↓
Refactor it
        ↓
Document it
        ↓
Commit it
```

I should not try to write "industry-standard code" from the first line.

Instead:

> **First make it work. Then make it clean. Then make it reliable.**

That is a much better way to grow as a software engineer.
