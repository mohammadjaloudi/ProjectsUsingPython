# 🏓 Turtle Pong Game

This is a simple **two-player Pong game** built using Python’s `turtle` graphics module.
The game features smooth paddle controls, ball physics, scoring, and increasing ball speed after paddle collisions.

---

## 🎮 How to Play

* **Player 1 (Left Paddle - Red)**

  * Move **Up**: `W`
  * Move **Down**: `S`

* **Player 2 (Right Paddle - Blue)**

  * Move **Up**: `↑` (Up Arrow)
  * Move **Down**: `↓` (Down Arrow)

The goal is to prevent the ball from passing your paddle.
Each time the ball passes your paddle, the opponent scores **1 point**.

---

## ⚙️ Features

✅ Two-player local game

✅ Real-time ball movement & bouncing off walls

✅ Paddle collision detection

✅ Ball speed increases after each paddle hit

✅ Scoreboard displayed at the top

---

## 🚀 Getting Started

### Requirements

* Python 3.x installed

### Run the Game

```bash
python BongGame.py
```

---

## 📝 Game Logic

* The ball starts in the middle with a random direction.
* When the ball hits the top or bottom border, it bounces back.
* If the ball passes beyond the paddles, the opponent gets a point.
* After each point, the ball resets to the center with base speed.
* Every paddle collision increases the ball speed slightly, making the game harder.

---

## 🎨 Preview

When you run the game, you’ll see:

* A **red paddle** on the left
* A **blue paddle** on the right
* A **white ball** moving across the screen
* The current score displayed at the top

---

## 💡 Ideas for Improvement

* Add a **winning score** limit (e.g., first to 10 wins)
* Play **sound effects** when the ball hits paddles or walls
* Add **single-player mode** with AI-controlled paddle
* Customize paddle/ball colors and speed settings

---

## 🏆 Credits

Made with ❤️ using Python and Turtle Graphics.
