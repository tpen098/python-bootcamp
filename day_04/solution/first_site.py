from flask import Flask
from markupsafe import escape

app = Flask(__name__)


@app.get("/")
def home():
    return "Welcome to my site"


@app.get("/about")
def about():
    return "I am learning Python web development"


@app.get("/hello/<name>")
def hello(name):
    return f"Hello, {escape(name)}!"


if __name__ == "__main__":
    app.run(debug=True)
