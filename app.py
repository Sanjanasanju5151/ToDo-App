from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM lists")
    lists = cursor.fetchall()

    conn.close()
    return render_template("index.html", lists=lists)


@app.route("/add_list", methods=["POST"])
def add_list():
    name = request.form["list_name"]

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO lists (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)