
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM lists")
    lists = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE completed = 1")
    completed_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE completed = 0")
    pending_tasks = cursor.fetchone()[0]

    all_tasks = {}

    for todo_list in lists:
        cursor.execute(
            "SELECT * FROM tasks WHERE list_id = ?",
            (todo_list[0],)
        )
        all_tasks[todo_list[0]] = cursor.fetchall()

    conn.close()

    return render_template(
    "index.html",
    lists=lists,
    all_tasks=all_tasks,
    completed_tasks=completed_tasks,
    pending_tasks=pending_tasks
)


@app.route("/add_list", methods=["POST"])
def add_list():
    name = request.form["list_name"]

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO lists (name) VALUES (?)",
        (name,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/add_task/<int:list_id>", methods=["POST"])
def add_task(list_id):
    title = request.form["task_title"]

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (list_id, title) VALUES (?, ?)",
        (list_id, title)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete_task/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?", (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete_list/<int:list_id>", methods=["POST"])
def delete_list(list_id):

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE list_id = ?", (list_id,)
    )

    cursor.execute(
        "DELETE FROM lists WHERE id = ?", (list_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/edit_list/<int:list_id>", methods=["GET", "POST"])
def edit_list(list_id):

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["list_name"]

        cursor.execute(
            "UPDATE lists SET name = ? WHERE id = ?",
            (name, list_id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM lists WHERE id = ?", (list_id,)
    )

    todo_list = cursor.fetchone()

    conn.close()

    return render_template("edit_list.html", todo_list=todo_list)


@app.route("/edit_task/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    if request.method == "POST":
        title = request.form["task_title"]

        cursor.execute(
            "UPDATE tasks SET title = ? WHERE id = ?",
            (title, task_id)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?", (task_id,)
    )

    task = cursor.fetchone()

    conn.close()

    return render_template("edit_task.html", task=task)


@app.route("/complete_task/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = NOT completed WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")





if __name__ == "__main__":
    app.run(debug=True)
