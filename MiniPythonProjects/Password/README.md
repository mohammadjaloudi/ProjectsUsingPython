# 🔑 Password Generator (Python)

A simple **command-line password generator** built with Python.
It creates **strong, randomized passwords** using a mix of lowercase letters, uppercase letters, digits, and punctuation.

---

## 🎯 Features

* Generate **secure passwords** with a length between **8–20 characters**.
* Ensures each password contains:

  * Lowercase letters (a–z)
  * Uppercase letters (A–Z)
  * Digits (0–9)
  * Punctuation (e.g., !, @, #, \$)
* Stores all generated passwords during the session.
* Interactive **menu system** for easy use.
* Input validation for incorrect choices and sizes.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python RandomPasswordGenerator.py
   ```

---

## 📂 Example Menu

```text
Welcome to our password generator
Please choose your option:
1. Create password
2. Exit
```

---

## 📌 Example Usage

### 🔐 Creating Passwords

```text
Enter your choice: 1
Enter your password size (8 - 20): 12
The created password is: &pQ4d@F9X!g
```

### 🚪 Exiting

```text
Enter your choice: 2
Thanks for using our password generator.
Generated passwords:
Password 1 is: &pQ4d@F9X!g
```

### ⚠️ Invalid Input Example

```text
Enter your choice: 1
Enter your password size (8 - 20): 25
Invalid size! Please follow the instructions!
```

---

## 📄 License

This project is open-source and free to use.
