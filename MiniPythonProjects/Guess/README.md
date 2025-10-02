# 🎮 Code Guessing Game (Python)

A fun **command-line guessing game** built with Python.
The computer generates a random secret code using **uppercase letters (A–Z)**, and you must guess it within **10 attempts**.

---

## 🎯 Features

* Randomly generates a code of size **2–5** characters.
* Ensures **unique letters** in the code.
* Shuffles and displays the **available characters** to help you guess.
* Tracks the number of **correct letters in the right position**.
* Limited to **10 attempts** per game.
* Clear **win/lose messages**.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python GuessTheCode.py
   ```

---

## 📂 Example Gameplay

```text
The code's characters are: ['B', 'X', 'Q']
You have 10 attempts to guess the code of size 3
Enter your guess: BQX
Your guess BQX has 1 correct characters in the right position. You have 9 attempts left.
```

### ✅ Winning Example

```text
Enter your guess: QXB
You won :)
8 attempts left
```

### ❌ Losing Example

```text
You lost :(
The code was QXB
Good luck next time
```

---

## 📄 License

This project is open-source and free to use.

