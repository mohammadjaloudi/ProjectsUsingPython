# 🎴 UNO (Python Console Game)

A simple, text-based **UNO-like card game** built in Python.
Players take turns playing cards that match the **color** or **number/symbol** of the top card in the pile.
Special action cards (`+2`, `+4`, `Skip`, `Reverse`, `Change Color`) are included for added strategy.

---

## 🎮 How to Play

1. Run the script in your terminal.
2. Enter the **number of players**.
3. Enter the **number of cards per player**.
4. Players take turns:

   * Play a card that matches the **color** or **number/symbol** of the pile’s top card.
   * Or type **`draw`** to pick a card from the deck.
5. First player to run out of cards **wins the game! 🎉**

---

## ⚙️ Features

✅ Supports **2+ players**

✅ **Randomized deck shuffle** each game

✅ Special action cards:

* `+2` → Next player draws 2
* `+4` → Next player draws 4 and current player chooses a color
* `CC` → Color change card
* `S` → Skip next player
* `R` → Reverse play direction

✅ Automatic **pile recycling** when the deck runs low

✅ Console-based input/output (easy to play anywhere)

---

## 🚀 Getting Started

### Requirements

* Python 3.x

### Run the Game

```bash
python UNO.py
```

---

## 📝 Example Gameplay

```
Enter the number of players: 3
Enter the number of cards per player: 5
Starting card: 3R

Player 1's turn. Your hand: ['7R', 'SY', '+2B', '5Y', 'CC']
Top card on the pile: 3R
Enter your card to play (or type 'draw' to draw a card): 7R

Player 2's turn. Your hand: ['2B', '+4', 'RB', '9Y', '1G']
Top card on the pile: 7R
Enter your card to play (or type 'draw' to draw a card): draw
You drew a card. Your new hand: ['2B', '+4', 'RB', '9Y', '1G', '3G']
```

---

## 💡 Ideas for Improvement

* Add **UNO call rule** (must say “UNO” when 1 card left).
* Implement **scoring system** across multiple rounds.
* Add **AI players** for solo play.
* Improve input validation and game flow.
* Support saving/loading games.

---

## 🏆 Credits

Made with ❤️ using Python.
