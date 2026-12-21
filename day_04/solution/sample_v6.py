from flask import Flask, render_template

app = Flask(__name__)

team = ["Ana Cruz", "Ben Santos", "Carla Diaz"]


@app.get("/team")
def show_team():
    return render_template("team.html", team=team)


if __name__ == "__main__":
    app.run(debug=True)
