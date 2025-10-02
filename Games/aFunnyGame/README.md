# 🔤 Word Search Puzzle (Python Console Game)

A **word search puzzle** game built in Python where words are hidden in a **10x10 grid**.
Find all the hidden words to win!

---

## 🎮 How to Play

1. Run the script in your terminal.
2. The game will generate a **10x10 random grid** of letters.
3. A random list of **3–5 words** will be hidden inside the grid (horizontally, vertically, or reversed).
4. On your turn:

   * Enter the **start position** (`x y`) of the word.
   * Enter the **end position** (`x y`).
   * Enter the **direction** (`U`, `D`, `L`, `R`).
5. If your guess is correct, the word will be marked in the grid with **`$` symbols**.
6. Continue until you find **all the hidden words**.

---

## ⚙️ Features

✅ Random **word selection** (3–5 words per game)

✅ Random **placement** of words (up, down, left, right)

✅ Grid filled with **random letters** for extra challenge

✅ Tracks your **attempts** until victory

✅ Words are **revealed with `$`** when guessed correctly

---

## 🚀 Getting Started

### Requirements

* Python 3.x

### Run the Game

```bash
python WordScrambleGame.py
```

---

## 📝 Example Gameplay

```
Welcome to Word Scramble Game
A | L | E | R | T | X | Z | A | B | L
---------------------------------------
Y | O | Y | O | P | Q | R | E | M | N
---------------------------------------
...

Find these words: ['ALERT', 'YOYO', 'SCHOOL']

You still have: 3 words to win
Enter the first position (1 - 10): 2 1
Enter the last position (1 - 10): 2 4
Enter the direction (R): R
Checking word: YOYO
You are correct!

You still have: 2 words to win
```

---

## 💡 Ideas for Improvement

* Add **diagonal word placement**.
* Add **difficulty levels** (larger grid, more words).
* Add **timer mode** to race against the clock.
* Add **color highlighting** in terminal (with `colorama`).
* Save **high scores**.

---

## 🏆 Credits

Made with ❤️ in Python.
