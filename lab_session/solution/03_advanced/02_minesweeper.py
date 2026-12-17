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
        self.mine_cells = set()
        self.revealed = set()
        self.flagged = set()
        self.lost = False

    def neighbors(self, row: int, column: int) -> list[tuple[int, int]]:
        cells = []

        for near_row in range(row - 1, row + 2):
            for near_column in range(column - 1, column + 2):
                inside = 0 <= near_row < self.rows and 0 <= near_column < self.columns

                if inside and (near_row, near_column) != (row, column):
                    cells.append((near_row, near_column))

        return cells

    def place_mines(self, safe_row: int, safe_column: int):
        safe_cells = self.neighbors(safe_row, safe_column) + [(safe_row, safe_column)]
        open_cells = []

        for row in range(self.rows):
            for column in range(self.columns):
                if (row, column) not in safe_cells:
                    open_cells.append((row, column))

        self.mine_cells = set(random.sample(open_cells, self.mines))

    def count_mines_near(self, row: int, column: int) -> int:
        count = 0

        for cell in self.neighbors(row, column):
            if cell in self.mine_cells:
                count += 1

        return count

    def reveal(self, row: int, column: int):
        if (row, column) in self.flagged or (row, column) in self.revealed:
            return

        if not self.mine_cells:
            self.place_mines(row, column)

        if (row, column) in self.mine_cells:
            self.lost = True
            self.revealed.add((row, column))
            return

        to_check = [(row, column)]

        while to_check:
            cell = to_check.pop(0)

            if cell in self.revealed or cell in self.flagged:
                continue

            self.revealed.add(cell)

            if self.count_mines_near(cell[0], cell[1]) == 0:
                to_check.extend(self.neighbors(cell[0], cell[1]))

    def toggle_flag(self, row: int, column: int):
        if (row, column) in self.revealed:
            return

        if (row, column) in self.flagged:
            self.flagged.remove((row, column))
        else:
            self.flagged.add((row, column))

    @property
    def won(self) -> bool:
        return not self.lost and len(self.revealed) == self.rows * self.columns - self.mines

    def label(self, row: int, column: int) -> str:
        if (row, column) in self.flagged:
            return "F"

        if (row, column) not in self.revealed and not self.lost:
            return ""

        if (row, column) in self.mine_cells:
            return "*"

        if (row, column) not in self.revealed:
            return ""

        count = self.count_mines_near(row, column)
        return str(count) if count else ""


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
    for row in range(ROWS):
        for column in range(COLUMNS):
            button = cells[row][column]
            label = board.label(row, column)
            button.text = label

            if (row, column) in board.revealed:
                button.bg = "#e2e8f0"
                button.text_color = NUMBER_COLORS[int(label)] if label.isdecimal() else "#1f2937"
                button.disable()
            else:
                button.bg = "#cbd5e1"
                button.text_color = "#b91c1c"

    if board.lost:
        status.value = "Boom! You hit a mine"
        for row in cells:
            for button in row:
                button.disable()
    elif board.won:
        status.value = "You cleared the board!"
        for row in cells:
            for button in row:
                button.disable()
    else:
        status.value = f"{MINES} mines · {len(board.flagged)} flags"


def click(row: int, column: int):
    if flag_mode.value == 1:
        board.toggle_flag(row, column)
    else:
        board.reveal(row, column)

    refresh()


def new_game():
    board.reset()

    for row in cells:
        for button in row:
            button.enable()

    refresh()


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
