import sqlite3

DB_NAME = "students.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            group_name TEXT NOT NULL,
            grade INTEGER,
            age INTEGER
        )
    ''')
    
    cursor.execute("SELECT COUNT(*) FROM students")
    if cursor.fetchone()[0] == 0:
        students = [
            ("Иванов Иван", "ИСП-101", 5, 18),
            ("Петров Пётр", "ИСП-101", 4, 19),
            ("Сидоров Алексей", "ИСП-102", 3, 18),
            ("Смирнова Анна", "ИСП-102", 5, 20),
            ("Кузнецов Максим", "ИСП-101", 4, 17)
        ]
        cursor.executemany(
            "INSERT INTO students (name, group_name, grade, age) VALUES (?, ?, ?, ?)",
            students
        )
        conn.commit()
    conn.close()

def show_all():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    
    print("\n--- Все студенты ---")
    if not rows:
        print("Список пуст.")
        return
    for row in rows:
        print(f"ID: {row['id']} | ФИО: {row['name']:<18} | Группа: {row['group_name']:<10} | Оценка: {row['grade']} | Возраст: {row['age']}")

def add_student():
    name = input("Введите ФИО: ").strip()
    group = input("Введите группу: ").strip()
    try:
        grade = int(input("Введите оценку: "))
        age = int(input("Введите возраст: "))
    except ValueError:
        print("Ошибка: оценка и возраст должны быть числами.")
        return
        
    conn = get_connection()
    conn.execute(
        "INSERT INTO students (name, group_name, grade, age) VALUES (?, ?, ?, ?)",
        (name, group, grade, age)
    )
    conn.commit()
    conn.close()
    print(f"Студент {name} добавлен.")

def find_by_group():
    group = input("Введите группу: ").strip()
    conn = get_connection()
    rows = conn.execute("SELECT * FROM students WHERE group_name = ?", (group,)).fetchall()
    conn.close()
    
    print(f"\n--- Студенты группы {group} ---")
    if not rows:
        print("Никого не найдено.")
    else:
        for row in rows:
            print(f"ID: {row['id']} | {row['name']} | Оценка: {row['grade']}")

def find_by_grade():
    try:
        grade = int(input("Введите оценку: "))
    except ValueError:
        print("Ошибка: оценка должна быть числом.")
        return
        
    conn = get_connection()
    rows = conn.execute("SELECT * FROM students WHERE grade = ?", (grade,)).fetchall()
    conn.close()
    
    print(f"\n--- Студенты с оценкой {grade} ---")
    if not rows:
        print("Никого не найдено.")
    else:
        for row in rows:
            print(f"ID: {row['id']} | {row['name']} | Группа: {row['group_name']}")

def update_grade():
    try:
        student_id = int(input("Введите ID студента: "))
        new_grade = int(input("Введите новую оценку: "))
    except ValueError:
        print("Ошибка: ID и оценка должны быть числами.")
        return
        
    conn = get_connection()
    row = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if not row:
        print("Студент с таким ID не найден.")
    else:
        conn.execute("UPDATE students SET grade = ? WHERE id = ?", (new_grade, student_id))
        conn.commit()
        print(f"Оценка студента {row['name']} изменена на {new_grade}.")
    conn.close()

def delete_student():
    try:
        student_id = int(input("Введите ID студента для удаления: "))
    except ValueError:
        print("Ошибка: ID должен быть числом.")
        return
        
    conn = get_connection()
    row = conn.execute("SELECT * FROM students WHERE id = ?", (student_id,)).fetchone()
    if not row:
        print("Студент с таким ID не найден.")
    else:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        print(f"Студент {row['name']} удалён.")
    conn.close()
    
    show_all()

def show_older_than():
    try:
        age = int(input("Показать студентов старше возраста: "))
    except ValueError:
        print("Ошибка: возраст должен быть числом.")
        return
        
    conn = get_connection()
    rows = conn.execute("SELECT * FROM students WHERE age > ?", (age,)).fetchall()
    conn.close()
    
    print(f"\n--- Студенты старше {age} лет ---")
    if not rows:
        print("Никого не найдено.")
    else:
        for row in rows:
            print(f"{row['name']} | Возраст: {row['age']}")

def show_average_grade():
    conn = get_connection()
    avg = conn.execute("SELECT AVG(grade) FROM students").fetchone()[0]
    conn.close()
    if avg is not None:
        print(f"\nСредняя оценка всех студентов: {avg:.2f}")
    else:
        print("\nВ базе нет студентов.")

def main():
    init_db()
    while True:
        print("\n===== УЧЁТ СТУДЕНТОВ =====")
        print("1. Показать всех студентов")
        print("2. Добавить студента")
        print("3. Найти студентов по группе")
        print("4. Найти студентов по оценке")
        print("5. Изменить оценку")
        print("6. Удалить студента")
        print("7. [Доп] Показать студентов старше возраста")
        print("8. [Доп] Средняя оценка всех студентов")
        print("0. Выход")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            show_all()
        elif choice == "2":
            add_student()
        elif choice == "3":
            find_by_group()
        elif choice == "4":
            find_by_grade()
        elif choice == "5":
            update_grade()
        elif choice == "6":
            delete_student()
        elif choice == "7":
            show_older_than()
        elif choice == "8":
            show_average_grade()
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()
