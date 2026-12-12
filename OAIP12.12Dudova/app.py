import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            direction TEXT NOT NULL,
            goal TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    name = request.form["username"].strip()
    age_text = request.form["age"]
    direction = request.form["direction"]
    goal = request.form["goal"].strip()

    if not name:
        return render_template("index.html", error="Введите имя.")
    
    if len(goal) < 5:
        return render_template("index.html", error="Цель должна содержать минимум 5 символов.")
    
    try:
        age = int(age_text)
    except ValueError:
        return render_template("index.html", error="Возраст должен быть числом.")
    
    if age < 14 or age > 100:
        return render_template("index.html", error="Возраст должен быть от 14 до 100 лет.")

    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO applications (name, age, direction, goal) VALUES (?, ?, ?, ?)",
        (name, age, direction, goal)
    )
    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        name=name,
        age=age,
        direction=direction,
        goal=goal
    )

@app.route("/applications")
def show_applications():
    conn = sqlite3.connect("applications.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM applications ORDER BY id DESC")
    applications = cursor.fetchall()
    
    cursor.execute("SELECT COUNT(*) FROM applications")
    total = cursor.fetchone()[0]
    
    cursor.execute("SELECT AVG(age) FROM applications")
    avg_age_raw = cursor.fetchone()[0]
    avg_age = round(avg_age_raw) if avg_age_raw else 0
    
    conn.close()
    
    return render_template(
        "applications.html",
        applications=applications,
        total=total,
        avg_age=avg_age
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
