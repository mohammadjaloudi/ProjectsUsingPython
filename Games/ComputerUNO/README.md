# 🎴 UNO vs Computer (Python Console Game)

A **console-based UNO game** where you play **head-to-head against the computer**.
The game includes **classic UNO rules**, with number cards, Skip, Reverse, Draw Two, Wild, and Wild Draw Four cards.

---

## 🎮 How to Play

1. Run the script in your terminal.
2. You and the computer are both dealt **10 cards**.
3. The game begins with a starting card from the deck (not a special card).
4. On your turn:

   * Play a card that matches the **color** or **number/symbol** of the top card on the pile.
   * Or type **`D`** to draw a card if you have no playable cards.
5. Special cards work as follows:

   * `+2` → Next player draws 2 cards.
   * `+4` → Next player draws 4 cards & you choose the color.
   * `WC` → Wild card lets you choose the color.
   * `S` → Skips the next player’s turn.
   * `R` → Reverses direction (in 2-player mode, it acts like a skip).
6. The first player to **get rid of all their cards** wins. 🎉

---

## ⚙️ Features

✅ **Player vs Computer gameplay**

✅ Full **UNO deck** (Numbers, Skip, Reverse, +2, Wild, +4)

✅ **Smart computer AI** (chooses random valid moves)

✅ **Penalty stacking** (+2 and +4 accumulate)

✅ Color choosing after **Wild & +4 cards**

✅ **Turn-based pacing** with short delays for realism

---

## 🚀 Getting Started

### Requirements

* Python 3.x

### Run the Game

```bash
python UNOagainstConputer.py
```

---

## 📝 Example Gameplay

```
Welcome to UNO vs Computer!

Your turn! Top card on the pile: 5R
Your hand: ['1G', '+2R', 'WC', '7Y', 'R B', '3R', '9G', 'S Y', '4B', '+4']
Playable cards in your hand: ['+2R', '3R']
Choose a card to play (or D to draw): +2R

Computer's turn. Top card on the pile: +2R
Computer plays: +2B

Your turn! Top card on the pile: +2B
Penalty stack: 4
You must draw 4 cards...
```

---

## 💡 Ideas for Improvement

* Add **multi-player support** (local or networked).
* Implement **“UNO!” rule** (must declare UNO when at 1 card).
* Create **difficulty levels** for the computer (smart AI vs random).
* Add a **scoring system** for multi-round games.
* Save game progress for later continuation.

---

## 🏆 Credits

Made with ❤️ in Python.
