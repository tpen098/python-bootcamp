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
    for line in LINES:
        marks = [board[row][column] for row, column in line]
        if marks[0] != "" and marks.count(marks[0]) == 3:
            return marks[0]
    return None


def is_full(board: list[list[str]]) -> bool:
    return all(cell != "" for row in board for cell in row)


print(winner([["X", "X", "X"], ["O", "O", ""], ["", "", ""]]))  # X
print(winner([["O", "X", ""], ["X", "O", ""], ["", "X", "O"]]))  # O
print(winner([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]))  # None
print(is_full([["X", "O", "X"], ["X", "O", "O"], ["O", "X", "X"]]))  # True

game = {"board": [["", "", ""], ["", "", ""], ["", "", ""]], "turn": "X"}
score = {"X": 0, "O": 0, "Draw": 0}


def place(row: int, column: int):
    board = game["board"]

    if board[row][column] != "" or winner(board) is not None:
        return

    board[row][column] = game["turn"]
    cells[row][column].text = game["turn"]

    if winner(board) is not None:
        score[game["turn"]] += 1
        status.value = f"{game['turn']} wins!"
    elif is_full(board):
        score["Draw"] += 1
        status.value = "It's a draw"
    else:
        game["turn"] = "O" if game["turn"] == "X" else "X"
        status.value = f"{game['turn']}'s turn"
        return

    tally.value = f"X {score['X']} · O {score['O']} · Draws {score['Draw']}"


def new_game():
    game["board"] = [["", "", ""], ["", "", ""], ["", "", ""]]
    game["turn"] = "X"

    for row in cells:
        for cell in row:
            cell.text = ""

    status.value = "X's turn"


app = App(title="Tic-Tac-Toe", width=300, height=380, bg="#f1f5f9")

status = Text(app, text="X's turn", size=14, font="Arial", bold=True)
grid = Box(app, layout="grid")
cells = []
for row in range(3):
    cells.append([])
    for column in range(3):
        cell = PushButton(grid, text="", grid=[column, row], width=4, height=2, command=place, args=[row, column])
        cells[row].append(cell)

tally = Text(app, text="X 0 · O 0 · Draws 0", font="Arial")
PushButton(app, text="New game", command=new_game)

app.display()
