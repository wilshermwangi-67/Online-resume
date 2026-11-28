from flask import Flask, redirect, render_template
import sqlite3

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

app.run(debug=True)