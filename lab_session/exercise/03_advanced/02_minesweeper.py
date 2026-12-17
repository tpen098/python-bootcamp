import random

from guizero import App, Box, CheckBox, PushButton, Text

ROWS = 9
COLUMNS = 9
MINES = 10
NUMBER_COLORS = ["", "#2563eb", "#15803d", "#b91c1c", "#7c3aed", "#9a3412", "#0e7490", "#1f2937", "#64748b"]

"""
Rules:
Click a cell to reveal it. A number tells you how many of the 8 cells around it hide a mine
A cell with no mines around it reveals its neighbors too, which can open a whole area
The first click is always safe: place the mines after it, away from that cell and its neighbors
Turn on flag mode to mark a cell you think hides a mine. Flagged cells can't be revealed
You win when every cell without a mine is revealed, and lose when you reveal a mine
"""


class Board:
    def __init__(self, rows: int, columns: int, mines: int):
        self.rows = rows
        self.columns = columns
        self.mines = mines
        self.reset()

    def reset(self):
        """TODO: Start with empty sets for mine_cells, revealed, and flagged, and set lost to False

        Each cell is a (row, column) tuple
        """

    def neighbors(self, row: int, column: int) -> list[tuple[int, int]]:
        """TODO: Return the cells around (row, column) that are inside the board, not counting the cell itself"""

    def place_mines(self, safe_row: int, safe_column: int):
        """TODO: Pick self.mines random cells for mine_cells, skipping the safe cell and its neighbors

        random.sample(cells, count) picks count different items from a list
        """

    def count_mines_near(self, row: int, column: int) -> int:
        """TODO: Return how many neighbors are in mine_cells"""

    def reveal(self, row: int, column: int):
        """TODO: Reveal a cell

        Do nothing if the cell is flagged or already revealed
        Place the mines first if there are none yet
        A mine sets lost to True and is revealed
        Otherwise keep a to_check list that starts with this cell. Take cells from the front one at a time:
        skip revealed or flagged ones, reveal the rest, and add the neighbors of any cell with 0 mines near it
        """

    def toggle_flag(self, row: int, column: int):
        """TODO: Add the cell to flagged, or remove it if it's already there. Revealed cells can't be flagged"""

    @property
    def won(self) -> bool:
        """TODO: Return True if not lost and every cell without a mine is revealed"""

    def label(self, row: int, column: int) -> str:
        """TODO: Return what the cell shows

        "F" for a flag, "" for a hidden cell, "*" for a mine, the count for a number, "" for 0
        When the game is lost, show every mine, not only the one that was hit
        """


# Checks: a 3 by 3 board with one mine in the top left corner
check = Board(3, 3, 1)
check.mine_cells = {(0, 0)}
print(len(check.neighbors(0, 0)), len(check.neighbors(1, 1)))  # 3 8
print(check.count_mines_near(1, 1), check.count_mines_near(2, 2))  # 1 0
check.reveal(2, 2)
print(len(check.revealed), check.won)  # 8 True
print(check.label(1, 1), check.label(0, 0) == "")  # 1 True


board = Board(ROWS, COLUMNS, MINES)


def refresh():
    # TODO: Put each cell's label on its button
    # TODO: Revealed buttons get a "#e2e8f0" background, a color from NUMBER_COLORS, and are disabled
    # TODO: Hidden buttons get a "#cbd5e1" background and a red "#b91c1c" text color for flags
    # TODO: Show "Boom! You hit a mine", "You cleared the board!", or "10 mines · 2 flags" in status
    # TODO: Disable every button once the game is lost or won
    pass


def click(row: int, column: int):
    # TODO: Flag the cell when flag_mode is checked (its value is 1), otherwise reveal it, then refresh
    pass


def new_game():
    # TODO: Reset the board, enable every button, and refresh
    pass


app = App(title="Minesweeper", width=420, height=520, bg="#f1f5f9")

status = Text(app, text="", size=14, font="Arial", bold=True)
grid = Box(app, layout="grid")
cells = []

for row in range(ROWS):
    cell_row = []

    for column in range(COLUMNS):
        cell = PushButton(grid, text="", width=2, grid=[column, row], command=click, args=[row, column])
        cell_row.append(cell)

    cells.append(cell_row)

flag_mode = CheckBox(app, text="Flag mode")
PushButton(app, text="New game", command=new_game)

refresh()
app.display()

# Challenge: Add Easy, Medium, and Hard buttons that change the board size and the number of mines
# Challenge: Show how many seconds the game took when you win
