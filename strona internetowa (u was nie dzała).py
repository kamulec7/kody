import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/powitanie/<name>")
def greetings(name):
    return f"<p>Cześć, {name}</p>"

@app.route("/dobry wieczor/<name>")
def goodbye(name):
    return f"<p>Dobry wieczór, {name}</p>"

@app.route("/haslo")
def generate_password():
  password = "".join(
      random.choices(
          "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", k=10
      )
  )
  return f"<p>Twoje hasło: <strong>{password}</strong></p>"
