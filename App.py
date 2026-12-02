import tkinter as tk
from tkinter import messagebox, ttk
import database


class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task & Priority Manager")
        self.root.geometry("760x560")
        self.root.configure(bg="#758498")

        database.init_db()
        self._build_ui()
        self.refresh_tasks()

    def _build_ui(self):
        bg_main = "#758498"
        bg_card = "#ffffff"

        style = ttk.Style()
        style.theme_use("clam")

        # Slate grey main background + clean white card/table surfaces
        style.configure("TFrame", background=bg_main)
        style.configure(
            "TLabel", background=bg_card, foreground="#1e293b", font=("Segoe UI", 9)
        )
        style.configure(
            "TLabelframe",
            background=bg_card,
            bordercolor="#5c6b7f",
            relief="solid",
            borderwidth=1,
        )
        style.configure(
            "TLabelframe.Label",
            background=bg_card,
            foreground="#0f172a",
            font=("Segoe UI", 9, "bold"),
            padding=(4, 0),
        )
        style.configure(
            "Filter.TLabel",
            background=bg_main,
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
        )

        # Table styling
        style.configure(
            "Treeview",
            background=bg_card,
            fieldbackground=bg_card,
            foreground="#1e293b",
            rowheight=28,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background="#e2e8f0",
            foreground="#0f172a",
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map("Treeview.Heading", background=[("active", "#cbd5e1")])

        # Custom button styles
        style.configure(
            "Add.TButton",
            background="#2563eb",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padding=(12, 6),
            borderwidth=0,
            focuscolor="",
        )
        style.map(
            "Add.TButton",
            background=[("active", "#1d4ed8"), ("pressed", "#1e40af")],
        )

        style.configure(
            "Done.TButton",
            background="#16a34a",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padding=(12, 6),
            borderwidth=0,
            focuscolor="",
        )
        style.map(
            "Done.TButton",
            background=[("active", "#15803d"), ("pressed", "#166534")],
        )

        style.configure(
            "Delete.TButton",
            background="#dc2626",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padding=(12, 6),
            borderwidth=0,
            focuscolor="",
        )
        style.map(
            "Delete.TButton",
            background=[("active", "#b91c1c"), ("pressed", "#991b1b")],
        )

        input_frame = ttk.LabelFrame(self.root, text="New Task", padding=12)
        input_frame.pack(fill="x", padx=12, pady=8)

        ttk.Label(input_frame, text="Task:").grid(row=0, column=0, sticky="w")
        self.title_entry = ttk.Entry(input_frame, width=28)
        self.title_entry.grid(row=0, column=1, padx=5)

        ttk.Label(input_frame, text="Category:").grid(row=0, column=2, sticky="w")
        self.category_entry = ttk.Entry(input_frame, width=14)
        self.category_entry.grid(row=0, column=3, padx=5)

        ttk.Label(input_frame, text="Priority:").grid(row=0, column=4, sticky="w")
        self.priority_var = tk.StringVar(value="Medium")
        priority_box = ttk.Combobox(
            input_frame,
            textvariable=self.priority_var,
            values=["High", "Medium", "Low"],
            state="readonly",
            width=9,
        )
        priority_box.grid(row=0, column=5, padx=5)

        ttk.Label(input_frame, text="Due (YYYY-MM-DD):").grid(
            row=1, column=0, sticky="w", pady=(8, 0)
        )
        self.due_entry = ttk.Entry(input_frame, width=16)
        self.due_entry.grid(row=1, column=1, sticky="w", padx=5, pady=(8, 0))

        add_btn = ttk.Button(
            input_frame, text="Add Task", style="Add.TButton", command=self.handle_add
        )
        add_btn.grid(row=1, column=5, sticky="e", pady=(8, 0))

        filter_frame = ttk.Frame(self.root, padding=(12, 4))
        filter_frame.pack(fill="x")

        ttk.Label(filter_frame, text="Search:", style="Filter.TLabel").pack(side="left")
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(filter_frame, textvariable=self.search_var, width=24)
        search_entry.pack(side="left", padx=6)
        search_entry.bind("<KeyRelease>", lambda event: self.refresh_tasks())

        ttk.Label(filter_frame, text="Filter:", style="Filter.TLabel").pack(
            side="left", padx=(10, 4)
        )
        self.filter_var = tk.StringVar(value="All")
        filter_box = ttk.Combobox(
            filter_frame,
            textvariable=self.filter_var,
            values=["All", "High", "Medium", "Low"],
            state="readonly",
            width=10,
        )
        filter_box.pack(side="left")
        filter_box.bind("<<ComboboxSelected>>", lambda event: self.refresh_tasks())

        columns = ("id", "status", "title", "category", "priority", "due_date")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=13)
        self.tree.heading("id", text="ID")
        self.tree.heading("status", text="Status")
        self.tree.heading("title", text="Task")
        self.tree.heading("category", text="Category")
        self.tree.heading("priority", text="Priority")
        self.tree.heading("due_date", text="Due Date")

        self.tree.column("id", width=45, anchor="center")
        self.tree.column("status", width=80, anchor="center")
        self.tree.column("title", width=270)
        self.tree.column("category", width=110)
        self.tree.column("priority", width=85, anchor="center")
        self.tree.column("due_date", width=110, anchor="center")

        self.tree.tag_configure("done", foreground="#6b7280")
        self.tree.tag_configure("high", foreground="#b91c1c")

        self.tree.pack(fill="both", expand=True, padx=12, pady=8)

        action_frame = ttk.Frame(self.root, padding=(12, 0, 12, 12))
        action_frame.pack(fill="x")

        ttk.Button(
            action_frame,
            text="Toggle Done",
            style="Done.TButton",
            command=self.handle_toggle,
        ).pack(side="left", padx=(0, 8))
        ttk.Button(
            action_frame,
            text="Delete Task",
            style="Delete.TButton",
            command=self.handle_delete,
        ).pack(side="left")

    def handle_add(self):
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showwarning("Missing Input", "Please enter a task title.")
            return

        database.add_task(
            title=title,
            category=self.category_entry.get(),
            priority=self.priority_var.get(),
            due_date=self.due_entry.get(),
        )
        self.title_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.due_entry.delete(0, tk.END)
        self.refresh_tasks()

    def _get_selected_task(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showinfo("Select a Task", "Please select a task row first.")
            return None
        return self.tree.item(selected[0], "values")

    def handle_toggle(self):
        row = self._get_selected_task()
        if not row:
            return
        task_id = int(row[0])
        is_done = row[1] == "Done"
        database.toggle_task(task_id, is_done)
        self.refresh_tasks()

    def handle_delete(self):
        row = self._get_selected_task()
        if not row:
            return
        task_id = int(row[0])
        database.delete_task(task_id)
        self.refresh_tasks()

    def refresh_tasks(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        rows = database.get_tasks(
            search_text=self.search_var.get(),
            priority_filter=self.filter_var.get(),
        )
        for task_id, title, category, priority, due_date, completed in rows:
            status = "Done" if completed else "Pending"

            if completed:
                row_tags = ("done",)
            elif priority == "High":
                row_tags = ("high",)
            else:
                row_tags = ()

            self.tree.insert(
                "",
                tk.END,
                values=(task_id, status, title, category, priority, due_date or "-"),
                tags=row_tags,
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()


    
    root.mainloop()
