"""To-Do App - Flask + SQLite (CRUD dasar)."""
import sqlite3

from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
DB_PATH = "todo.db"


def get_db():
    # Simpan 1 koneksi per request di objek "g" bawaan Flask, biar tidak buka koneksi berkali-kali.
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row  # supaya bisa akses kolom pakai nama, misal row["title"]
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    db.commit()
    db.close()


# READ: tampilkan semua task
@app.route("/")
def index():
    db = get_db()
    tasks = db.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    return render_template("index.html", tasks=tasks)


# CREATE: tambah task baru
@app.route("/add", methods=["POST"])
def add():
    title = request.form.get("title", "").strip()
    if title:
        db = get_db()
        db.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        db.commit()
    return redirect(url_for("index"))


# UPDATE: toggle status selesai/belum
@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    db = get_db()
    db.execute("UPDATE tasks SET done = NOT done WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("index"))


# UPDATE: edit judul task
@app.route("/edit/<int:task_id>", methods=["POST"])
def edit(task_id):
    title = request.form.get("title", "").strip()
    if title:
        db = get_db()
        db.execute("UPDATE tasks SET title = ? WHERE id = ?", (title, task_id))
        db.commit()
    return redirect(url_for("index"))


# DELETE: hapus task
@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    init_db()  # pastikan tabel ada sebelum server jalan
    app.run(debug=True)
