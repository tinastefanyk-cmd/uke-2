from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Подключение к базе (создастся автоматически)
conn = sqlite3.connect("notes.db", check_same_thread=False)
cur = conn.cursor()
cur.execute('''
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY,
    note TEXT
)
''')

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        note = request.form.get("note")
        if note:
            cur.execute("INSERT INTO notes (note) VALUES (?)", (note,))
            conn.commit()
        return redirect("/")
    
    cur.execute("SELECT * FROM notes")
    notes = cur.fetchall()
    return render_template("index.html", notes=notes)

@app.route("/delete/<int:note_id>")
def delete_note(note_id):
    cur.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
