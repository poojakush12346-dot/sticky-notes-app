from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Database se connection banane ke liye
def connect_db():
    database = sqlite3.connect("notes.db")
    database.row_factory = sqlite3.Row
    return database


# Table create karne ke liye
def create_table():
    database = sqlite3.connect("notes.db")

    database.execute("""
    CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    color TEXT DEFAULT 'yellow',
    completed INTEGER DEFAULT 0,
    created_at TEXT

)
""")
    

    database.commit()
    database.close()


create_table()


# Home page
@app.route("/")
def home():
    database = connect_db()

    all_notes = database.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()

    database.close()

    return render_template("index.html", notes=all_notes)


# New note add karne ke liye
@app.route("/add", methods=["POST"])
def add_note():

    note_text = request.form["content"]
    note_color = request.form["color"]
    
    current_date= datetime.now().strftime("%d %b %y | %I:%M %P ")

    database = connect_db()

    database.execute(
        "INSERT INTO notes(content, color,created_at) VALUES (?, ?,?)",
        (note_text, note_color,current_date)
    )

    database.commit()
    database.close()

    return redirect("/")


# Note delete karne ke liye
@app.route("/delete/<int:note_id>")
def delete_note(note_id):

    database = connect_db()

    database.execute(
        "DELETE FROM notes WHERE id=?",
        (note_id,)
    )

    database.commit()
    database.close()

    return redirect("/")


# Note edit/save karne ke liye
@app.route("/edit/<int:note_id>", methods=["POST"])
def edit_note(note_id):

    updated_text = request.form["content"]

    database = connect_db()

    database.execute(
        "UPDATE notes SET content=? WHERE id=?",
        (updated_text, note_id)
    )

    database.commit()
    database.close()

    return redirect("/")


# Complete / Incomplete toggle
@app.route("/toggle/<int:note_id>")
def mark_note(note_id):

    database = connect_db()

    current_note = database.execute(
        "SELECT completed FROM notes WHERE id=?",
        (note_id,)
    ).fetchone()

    if current_note["completed"] == 1:
        new_status = 0
    else:
        new_status = 1

    database.execute(
        "UPDATE notes SET completed=? WHERE id=?",
        (new_status, note_id)
    )

    database.commit()
    database.close()

    return redirect("/")


# Note color change karne ke liye
@app.route("/color/<int:note_id>/<new_color>")
def change_note_color(note_id, new_color):

    database = connect_db()

    database.execute(
        "UPDATE notes SET color=? WHERE id=?",
        (new_color, note_id)
    )

    database.commit()
    database.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)