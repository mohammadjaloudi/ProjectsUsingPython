# 📝 To-Do List App (Python)

A simple **command-line To-Do List app** built in Python.
It allows users to **add tasks with a scheduled time, view tasks, and mark them as completed**.

---

## 🎯 Features

* Add tasks with a scheduled time (`HH:MM` format)
* Prevents overlapping tasks (tasks must be at least **1 hour apart**)
* Finish (remove) tasks by their number
* View all current tasks in an ordered list
* Interactive menu system

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python ToDoList.py
   ```

---

## 📂 Example Menu

```text
Welcome to our To Do List app
Here are the options we offer in our special To Do List app, please choose an option:
1. Add Task
2. Finish task
3. View tasks
4. Exit
```

---

## 📌 Example Usage

```text
Enter your option: 1
Enter the task that you want to add: Study Python
Enter the time of the task (HH:MM): 14:00
Task has been added successfully.

Enter your option: 1
Enter the task that you want to add: Workout
Enter the time of the task (HH:MM): 14:30
Time is unavailable

Enter your option: 3
Task 1 is: Study Python on time 14:00

Enter your option: 2
Enter the number of the task that you've finished: 1
Task done successfully! Good job :)

Enter your option: 3
No tasks exist :(
```

---

## 📄 License

This project is open-source and free to use.

