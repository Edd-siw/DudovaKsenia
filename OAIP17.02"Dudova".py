import json
import os
from datetime import datetime

DATA_FILE = "data.json"
STATUSES = {
    "1": "Планирование",
    "2": "В работе",
    "3": "Готов",
}


# Работа с файлом 
def load_data():
    """Загружает данные из JSON. При ошибке возвращает пустой список."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Файл данных повреждён или недоступен. Начинаем с чистого листа.")
        return []


def save_data(data):
    """Атомарно сохраняет данные в JSON (через временный файл)."""
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
    os.replace(tmp, DATA_FILE)  # защита от потери данных при сбое


# Вспомогательные функции 
def get_next_project_id(data):
    return max((p["id"] for p in data), default=0) + 1


def find_project(data, project_id):
    return next((p for p in data if p["id"] == project_id), None)


def ask_int(prompt):
    """Спрашивает число, пока пользователь не введёт корректно."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Нужно ввести число. Попробуй ещё раз.")


def ask_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Поле не может быть пустым.")


# Проекты 
def show_projects(data):
    print("\n=== Список проектов ===")
    if not data:
        print("Проектов пока нет.")
        return
    print(f"{'ID':<4}{'Название':<25}{'Статус':<15}{'Задач':<6}")
    print("-" * 50)
    for project in data:
        task_count = len(project.get("tasks", []))
        status = project.get("status") or "Не указан"
        print(f"{project['id']:<4}{project['name']:<25}{status:<15}{task_count:<6}")


def create_project(data):
    name = ask_non_empty("Введите название проекта: ")
    if any(p["name"].lower() == name.lower() for p in data):
        print(f"Проект с названием '{name}' уже существует.")
        return

    new_project = {
        "id": get_next_project_id(data),
        "name": name,
        "status": STATUSES["1"],
        "tasks": [],
    }
    data.append(new_project)
    save_data(data)
    print(f"Проект '{name}' создан (ID: {new_project['id']}).")


def change_project_status(data):
    show_projects(data)
    if not data:
        return
    project = find_project(data, ask_int("Введи ID проекта: "))
    if not project:
        print("Проект с таким ID не найден.")
        return

    print("\nДоступные статусы:")
    for key, value in STATUSES.items():
        print(f"{key}. {value}")
    choice = input("Выберите номер статуса: ").strip()
    if choice not in STATUSES:
        print("⚠ Неверный выбор.")
        return

    project["status"] = STATUSES[choice]
    save_data(data)
    print(f"Статус проекта '{project['name']}' → '{project['status']}'.")


def delete_project(data):
    show_projects(data)
    if not data:
        return
    project = find_project(data, ask_int("Введи ID проекта для удаления: "))
    if not project:
        print("⚠ Проект не найден.")
        return
    confirm = input(f"Удалить проект '{project['name']}'? (y/n): ").strip().lower()
    if confirm != "y":
        print("Отменено.")
        return
    data.remove(project)
    save_data(data)
    print(f"🗑 Проект '{project['name']}' удалён.")


# Задачи 
def add_task(data):
    show_projects(data)
    if not data:
        return
    project = find_project(data, ask_int("Введи ID проекта: "))
    if not project:
        print("⚠ Проект не найден.")
        return

    task_name = ask_non_empty("Введите название задачи: ")
    new_task = {
        "name": task_name,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    project["tasks"].append(new_task)
    save_data(data)
    print(f"Задача '{task_name}' добавлена в '{project['name']}'.")


def show_tasks(data):
    show_projects(data)
    if not data:
        return
    project = find_project(data, ask_int("Введи ID проекта: "))
    if not project:
        print("Проект не найден.")
        return

    print(f"\n=== Задачи проекта '{project['name']}' ===")
    if not project["tasks"]:
        print("Задач нет.")
        return
    for i, task in enumerate(project["tasks"], 1):
        mark = "✔" if task.get("done") else " "
        created = task.get("created_at", "")
        print(f"{i}. [{mark}] {task['name']}  ({created})")


def toggle_task(data):
    show_projects(data)
    if not data:
        return
    project = find_project(data, ask_int("Введи ID проекта: "))
    if not project or not project["tasks"]:
        print("⚠ Проект не найден или задач нет.")
        return
    for i, task in enumerate(project["tasks"], 1):
        mark = "✔" if task.get("done") else " "
        print(f"{i}. [{mark}] {task['name']}")

    idx = ask_int("Введи номер задачи: ") - 1
    if not 0 <= idx < len(project["tasks"]):
        print("Неверный номер.")
        return
    task = project["tasks"][idx]
    task["done"] = not task.get("done", False)
    save_data(data)
    print(f"Задача '{task['name']}' → {'выполнена' if task['done'] else 'не выполнена'}.")


# Меню 
def main():
    print("👋 Привет! Это твой менеджер проектов.")
    while True:
        print("\n=== Меню ===")
        print("1. Показать проекты")
        print("2. Создать проект")
        print("3. Добавить задачу")
        print("4. Показать задачи проекта")
        print("5. Изменить статус проекта")
        print("6. Отметить задачу выполненной")
        print("7. Удалить проект")
        print("0. Выход")

        choice = input("Выбери действие: ").strip()
        data = load_data()

        if choice == "1":
            show_projects(data)
        elif choice == "2":
            create_project(data)
        elif choice == "3":
            add_task(data)
        elif choice == "4":
            show_tasks(data)
        elif choice == "5":
            change_project_status(data)
        elif choice == "6":
            toggle_task(data)
        elif choice == "7":
            delete_project(data)
        elif choice == "0":
            if input("Точно выйти? (y/n): ").strip().lower() == "y":
                print("Пока!")
                break
        else:
            print("⚠ Такого пункта нет.")


if __name__ == "__main__":
    main()
