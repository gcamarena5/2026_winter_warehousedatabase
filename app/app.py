from flask import Flask
import os
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, World!</h1>"

@app.route("/user/<name>")
def greet(name):
    return f"<p>Welcome, {name}!</p>"

if __name__ == "__main__":
    app.run(debug=True)
