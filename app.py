from flask import Flask, render_template, request
from fetcher import fetch_case_data
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

DB_PATH = "instance/court_logs.db"

# Ensure instance folder exists
os.makedirs("instance", exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS logs
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  case_type TEXT,
                  case_no TEXT,
                  case_year TEXT,
                  timestamp TEXT,
                  raw_response TEXT)''')
    conn.commit()
    conn.close()

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    case_type = request.form["case_type"]
    case_number = request.form["case_number"]
    filing_year = request.form["filing_year"]

    case_data = fetch_case_data(case_type, case_number, filing_year)

    # Log to DB
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO logs (case_type, case_no, case_year, timestamp, raw_response) VALUES (?, ?, ?, ?, ?)",
              (case_type, case_number, filing_year, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), str(case_data)))
    conn.commit()
    conn.close()

    return render_template("result.html", case_data=case_data)

@app.route("/logs", methods=["GET"])
def logs():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM logs ORDER BY id DESC LIMIT 20")
    logs = c.fetchall()
    conn.close()
    return render_template("logs.html", logs=logs)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
