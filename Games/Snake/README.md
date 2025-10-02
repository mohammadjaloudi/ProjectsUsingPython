# 🐍 Snake Game

A classic **Snake game** built using Python’s `turtle` graphics module.
Eat the food, grow longer, and try to beat your high score — but don’t crash into yourself or the walls!

---

## 🎮 How to Play

* Use **W / A / S / D** keys to move:

  * `W` → Up
  * `S` → Down
  * `A` → Left
  * `D` → Right

* Eat the **red food** to grow longer and increase your score.

* The game ends if you:

  * Hit the walls 🧱
  * Run into yourself ❌

Your **current score** and **max score** are displayed at the top.

---

## ⚙️ Features

✅ Classic Snake gameplay

✅ Score & Max Score tracking

✅ Snake grows with every food eaten

✅ Speed increases gradually as you progress

✅ Automatic reset when you lose

---

## 🚀 Getting Started

### Requirements

* Python 3.x installed

### Run the Game

```bash
python SnakeGame.py
```

---

## 📝 Game Logic

* Each time the snake eats food, a new segment is added to its tail.
* The **snake’s speed increases** slightly, making the game harder.
* Colliding with the wall or your own body resets the game, but the **max score** is remembered.

---

## 🎨 Gameplay Preview

When you run the game, you’ll see:

* A **green snake head** 🟩
* A **red food** 🍎 appearing randomly
* Snake tail segments in **blue**
* A **lime border** around the game area

---

## 💡 Ideas for Improvement

* Add **levels** (with obstacles inside the arena).
* Play **sound effects** when eating or losing.
* Show a **“Game Over”** message instead of instant reset.
* Allow difficulty selection (slow, medium, fast).
* Add a **pause/resume** feature.

---

## 🏆 Credits

Made with ❤️ using Python and Turtle Graphics.
