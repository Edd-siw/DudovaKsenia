import sqlite3
from flask import Flask, render_template, request, redirect, flash

app = Flask(__name__)
app.secret_key = "change-this-key"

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

    return render_template("result.html", name=name, age=age, direction=direction, goal=goal)

@app.route("/applications")
def show_applications():
    search = request.args.get("search", "").strip()
    direction = request.args.get("direction", "")
    age_filter = request.args.get("age_filter", "")
    sort = request.args.get("sort", "new")

    conn = sqlite3.connect("applications.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    sql = "SELECT * FROM applications WHERE 1=1"
    params = []

    if search:
        sql += " AND name LIKE ?"
        params.append("%" + search + "%")
    if direction:
        sql += " AND direction = ?"
        params.append(direction)
    if age_filter == "under18":
        sql += " AND age < 18"
    elif age_filter == "adult":
        sql += " AND age >= 18"

    if sort == "old":
        sql += " ORDER BY id ASC"
    else:
        sql += " ORDER BY id DESC"

    cursor.execute(sql, params)
    applications = cursor.fetchall()
    conn.close()

    total = len(applications)
    return render_template(
        "applications.html",
        applications=applications,
        search=search,
        direction=direction,
        age_filter=age_filter,
        sort=sort,
        total=total
    )

@app.route("/delete/<int:application_id>", methods=["POST"])
def delete_application(application_id):
    conn = sqlite3.connect("applications.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM applications WHERE id = ?", (application_id,))
    conn.commit()
    conn.close()
    flash("Заявка успешно удалена!")
    return redirect("/applications")

@app.route("/edit/<int:application_id>", methods=["GET", "POST"])
def edit_application(application_id):
    conn = sqlite3.connect("applications.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["username"].strip()
        age_text = request.form["age"]
        direction = request.form["direction"]
        goal = request.form["goal"].strip()

        if not name or len(goal) < 5:
            conn.close()
            flash("Проверьте имя и цель.")
            return redirect(f"/edit/{application_id}")
        try:
            age = int(age_text)
        except ValueError:
            conn.close()
            flash("Возраст должен быть числом.")
            return redirect(f"/edit/{application_id}")
        if age < 14 or age > 100:
            conn.close()
            flash("Возраст должен быть от 14 до 100 лет.")
            return redirect(f"/edit/{application_id}")

        cursor.execute(
            """UPDATE applications
               SET name = ?, age = ?, direction = ?, goal = ?
               WHERE id = ?""",
            (name, age, direction, goal, application_id)
        )
        conn.commit()
        conn.close()
        flash("Заявка успешно обновлена!")
        return redirect("/applications")

    cursor.execute("SELECT * FROM applications WHERE id = ?", (application_id,))
    application = cursor.fetchone()
    conn.close()

    if application is None:
        return "Заявка не найдена", 404

    return render_template("edit.html", application=application)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
