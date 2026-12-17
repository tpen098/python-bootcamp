from guizero import App, Box, PushButton, Text

LINES = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
]


def winner(board: list[list[str]]) -> str | None:
    """TODO: Return "X" or "O" if they fill any of the LINES, otherwise None"""


def is_full(board: list[list[str]]) -> bool:
    """TODO: Return True when no cell is empty"""


print(winner([["X", "X", "X"], ["O", "O", ""], ["", "", ""]]))  # X
print(winner([["O", "X", ""], ["X", "O", ""], ["", "X", "O"]]))  # O
print(winner([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]))  # None
print(is_full([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]))  # True

game = {"board": [["", "", ""], ["", "", ""], ["", "", ""]], "turn": "X"}
score = {"X": 0, "O": 0, "Draw": 0}


def place(row: int, column: int):
    # TODO: Ignore the click if the cell is taken or the game is already won
    # TODO: Put the current mark on the board and on cells[row][column]
    # TODO: Show "X wins!" or "It's a draw" and update tally with "X 1 · O 0 · Draws 0"
    # TODO: Otherwise switch turns and show "O's turn"
    pass


def new_game():
    # TODO: Empty the board and every cell, give X the first turn, and show "X's turn"
    pass


app = App(title="Tic-Tac-Toe", width=300, height=380, bg="#f1f5f9")

status = Text(app, text="X's turn", size=14, font="Arial", bold=True)
grid = Box(app, layout="grid")
cells = []
# TODO: Fill cells with 3 rows of 3 PushButtons inside grid, each placed with grid=[column, row]
# TODO: Each button runs place with its own row and column (command=place, args=[row, column])

tally = Text(app, text="X 0 · O 0 · Draws 0", font="Arial")
PushButton(app, text="New game", command=new_game)

app.display()

# Challenge: Let one player face the computer, which takes a winning or blocking cell when it can
