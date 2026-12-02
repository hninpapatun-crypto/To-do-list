import sqlite3

DB_NAME = "tasks.db"


def connect():
    return sqlite3.connect(DB_NAME)


def init_db():
    with connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT DEFAULT 'General',
                priority TEXT DEFAULT 'Medium',
                due_date TEXT DEFAULT '',
                completed INTEGER DEFAULT 0
            )
            """
        )
        conn.commit()


def add_task(title, category, priority, due_date):
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO tasks (title, category, priority, due_date, completed)
            VALUES (?, ?, ?, ?, 0)
            """,
            (title.strip(), category.strip() or "General", priority, due_date.strip()),
        )
        conn.commit()


def get_tasks(search_text="", priority_filter="All"):
    query = """
        SELECT id, title, category, priority, due_date, completed
        FROM tasks
        WHERE title LIKE ?
    """
    params = [f"%{search_text.strip()}%"]

    if priority_filter != "All":
        query += " AND priority = ?"
        params.append(priority_filter)

    query += " ORDER BY completed ASC, id DESC"

    with connect() as conn:
        cursor = conn.execute(query, params)
        return cursor.fetchall()


def toggle_task(task_id, current_status):
    new_status = 0 if current_status else 1
    with connect() as conn:
        conn.execute(
            "UPDATE tasks SET completed = ? WHERE id = ?",
            (new_status, task_id),
        )
        conn.commit()


def delete_task(task_id):
    with connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
