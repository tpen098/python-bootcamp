from flask import Flask, render_template

app = Flask(__name__)


@app.get("/hello/<name>")
def hello(name):
    return render_template("hello.html", name=name, days=15)


if __name__ == "__main__":
    app.run(debug=True)
