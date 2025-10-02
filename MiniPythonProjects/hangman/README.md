# 🍎 Hangman Game (Python)

A simple **command-line Hangman game** built with Python.
The computer randomly chooses a **fruit name**, and you must guess it **one letter at a time** before your attempts run out.

---

## 🎯 Features

* Randomly selects a fruit name (e.g., APPLE, BANANA, KIWI).
* Player has **5 attempts** to guess the word.
* Accepts only **one letter guesses** (uppercase or lowercase).
* Reveals correctly guessed letters in their positions.
* Win if you guess the word before attempts run out.
* Clear **win/lose messages** with the hidden word revealed.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python Hangman.py
   ```

---

## 📂 Example Gameplay

```text
Welcome to the hangman game
This is a fruit name guessing game
Guess the word: _ _ _ _ _. You have 5 attempts left.
Guess a character: A
Your guess was correct.
Guess the word: A _ _ _ _. You have 5 attempts left.
Guess a character: Z
Your guess was wrong.
Guess the word: A _ _ _ _. You have 4 attempts left.
```

### ✅ Winning Example

```text
You won!
The word was APPLE.
You guessed it in 3 tries.
```

### ❌ Losing Example

```text
You lost.
Your attempts reached 0.
The word was: ORANGE.
```

---

## 📄 License

This project is open-source and free to use.

