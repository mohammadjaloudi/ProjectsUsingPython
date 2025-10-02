# ✅ Task Management System (Python)

A simple **command-line Task Management System** built with Python.
It allows users to **add, edit, delete, and view tasks**, each with details like title, description, due date, priority, and status.

---

## 🎯 Features

* Add tasks with:

  * Title
  * Description
  * Due date (`YYYY-MM-DD`)
  * Priority
  * Status
* Edit existing tasks (update any field)
* Delete tasks by selecting their index
* View all tasks in a structured format
* Simple interactive text-based menu

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python TaskManagerApplication.py
   ```

---

## 📂 Example Menu

```text
Welcome to task management system.
Here are the choices:
1. Add task.
2. Edit task.
3. Delete task.
4. View tasks.
5. Exit.
```

---

## 📌 Example Usage

```text
Enter your option: 1
Enter task title: Project Report
Enter task description: Finish final project report
Enter due date (YYYY-MM-DD): 2025-09-15
Enter priority: High
Enter status: Pending
Task added successfully.

Enter your option: 4
Task1:
Title: Project Report
Description: Finish final project report
Due date: 2025-09-15
Priority: High
Status: Pending

Enter your option: 2
Task1:
Title: Project Report
Description: Finish final project report
Due date: 2025-09-15
Priority: High
Status: Pending
Enter task number to edit: 1
Enter task title (Leave blank to keep the same): Project Report Updated
Enter task description (Leave blank to keep the same): 
Enter due date (YYYY-MM-DD) (Leave blank to keep the same): 
Enter priority (Leave blank to keep the same): Medium
Enter status (Leave blank to keep the same): Completed
Task updated successfully.
```

---

## 📄 License

This project is open-source and free to use.
