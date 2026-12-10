from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os
import redis

app = Flask(__name__)

DATABASE = "/data/notes.db"

def get_db():
    os.makedirs("/data", exist_ok=True)
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True
)

def get_visit_count():
    try:
        return cache.incr("visit_count")
    except redis.RedisError:
        return "Unavailable"

@app.route("/")
def home():
    initialize_database()

    conn = get_db()
    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    visits = get_visit_count()

    return render_template(
        "index.html",
        notes=notes,
        visits=visits
    )

@app.route("/add", methods=["POST"])
def add_note():
    content = request.form.get("content", "").strip()

    if content:
        conn = get_db()
        conn.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (content,)
        )
        conn.commit()
        conn.close()

    return redirect(url_for("home"))

@app.route("/delete/<int:note_id>", methods=["POST"])
def delete_note(note_id):
    conn = get_db()
    conn.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("home"))

if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
