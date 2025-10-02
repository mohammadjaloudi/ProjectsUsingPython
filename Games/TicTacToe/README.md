# ❌⭕ Tic-Tac-Toe (Console Game)

A simple **Tic-Tac-Toe** game for two players, playable in the terminal.
Players take turns placing **X** and **O** on a 3x3 board until someone wins or the game ends in a draw.

---

## 🎮 How to Play

1. Run the program in your terminal.

2. The game will ask:

   ```
   Do you want to start a new game? (y/n):
   ```

   * Enter `y` to start a new game.
   * Enter `n` to quit.

3. Players take turns choosing a position (1–9) on the grid:

   ```
   1 2 3
   4 5 6
   7 8 9
   ```

4. The chosen number is replaced with either **X** or **O**, depending on the player’s turn.

5. The game ends when:

   * A player gets **3 in a row** (horizontal, vertical, or diagonal).
   * The board is full (resulting in a draw).

---

## ⚙️ Features

✅ Two-player console gameplay

✅ Input validation (prevents choosing occupied or invalid positions)

✅ Win detection (rows, columns, diagonals)

✅ Detects draws when all positions are filled

✅ Option to restart after each game

---

## 🚀 Getting Started

### Requirements

* Python 3.x

### Run the Game

```bash
python TicTacToe.py
```

---

## 📝 Example Gameplay

```
Do you want to start a new game? (y/n): y
Current game:
1 2 3
4 5 6
7 8 9
Player X, enter position: 1
Current game:
X 2 3
4 5 6
7 8 9
Player O, enter position: 5
...
Player X wins!
```

---

## 💡 Ideas for Improvement

* Add **single-player mode** with AI (minimax algorithm).
* Add **score tracking** across multiple rounds.
* Improve display with a cleaner board layout.
* Allow **custom symbols** instead of just X and O.

---

## 🏆 Credits

Made with ❤️ in Python.
