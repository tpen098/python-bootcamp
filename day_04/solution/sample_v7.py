from flask import Flask, render_template

app = Flask(__name__)

leave = {"Ana Cruz": 15, "Ben Santos": 10, "Carla Diaz": 0}


@app.get("/team")
def show_team():
    return render_template("team_leave.html", leave=leave)


if __name__ == "__main__":
    app.run(debug=True)
