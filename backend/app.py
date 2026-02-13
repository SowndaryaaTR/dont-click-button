from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB = "clicks.db"

# --- Initialize Database ---
def init_db():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS counter (
            clicks INTEGER
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM counter")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO counter (clicks) VALUES (0)")

    conn.commit()
    conn.close()

init_db()

# --- Click API ---
@app.route("/click", methods=["POST"])
def click():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("UPDATE counter SET clicks = clicks + 1")
    conn.commit()

    cursor.execute("SELECT clicks FROM counter")
    clicks = cursor.fetchone()[0]

    conn.close()

    return jsonify({"clicks": clicks})

if __name__ == "__main__":
    app.run(debug=True)
