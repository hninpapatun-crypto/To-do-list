# To-do-list
# Task & Priority Manager (To-Do List App)

A desktop task management application built with **Python**, **Tkinter**, and **SQLite**. Designed with a modular architecture separating database persistence from the graphical user interface to support full CRUD operations, live search, and priority filtering.

---

## Key Features
- **Full CRUD Operations:** Create, view, update completion status, and delete tasks stored persistently in a local SQLite database (`tasks.db`).
- **Priority & Category Tagging:** Organize tasks by custom categories and assign `High`, `Medium`, or `Low` priority levels.
- **Live Search & Filtering:** Search tasks by keyword in real time and filter by priority level.
- **Input Validation:** Prevents empty task entries and ensures valid task selection before updating or deleting records.

---

## Tech Stack & Architecture
- **Language:** Python 3
- **GUI Framework:** Tkinter (`ttk.Treeview`, `Combobox`, `LabelFrame`)
- **Database:** SQLite (`sqlite3` with parameterized SQL queries)

### Project Structure
```text
To-do-list/
├── app.py          # Tkinter GUI layout, event callbacks, and table rendering
├── database.py     # SQLite connection and parameterized CRUD query functions
└── README.md       # Project documentation
