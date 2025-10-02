# 💬 Message Management System (Python)

A simple **command-line based message management system** built with Python.
It allows users to **send, delete, and display messages** with timestamps.

---

## 🎯 Features

* **Send messages** (stored with the current date & time).
* **Delete messages** by content, with an optional timestamp for precise removal.
* **Display all messages** in the archive with their timestamps.
* **Interactive menu system** with clear options.
* Input validation for **time format** and **menu choices**.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python MessagesManagementSystem.py
   ```

---

## 📂 Example Menu

```text
Welcome to our message management system
Enter your choice:
1. Send a message
2. Delete a message
3. Display messages
4. Exit
```

---

## 📌 Example Usage

### ✉️ Sending a Message

```text
Enter your option: 1
Enter your message: Hello World
Message sent successfully
```

### 🗑️ Deleting a Message

```text
Enter your option: 2
Enter the message you want to remove: Hello World
Do you want to specify a time? (y/n): n
Message deleted successfully
```

### 📜 Displaying Messages

```text
Enter your option: 3
Message: Hi there on: 2025-09-10 22:10:34
Message: Welcome! on: 2025-09-10 22:11:05
```

### ❌ Exiting

```text
Enter your option: 4
Thanks for using our social media app
```

---

## 📄 License

This project is open-source and free to use.
