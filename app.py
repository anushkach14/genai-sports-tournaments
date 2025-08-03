from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)
DB_NAME = "tournaments.db"

@app.route("/")
def index():
    return render_template("index.html")  # Serves the UI

@app.route("/tournaments", methods=["GET"])
def get_tournaments():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM tournaments")
    rows = cur.fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

if __name__ == "__main__":
    app.run(debug=True)
