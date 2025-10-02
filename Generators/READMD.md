# Sudoku Generator (Python)

This is a simple **Sudoku Puzzle Generator** written in Python.  
It generates a fully solved Sudoku board using backtracking and then removes numbers based on the chosen difficulty.

---

## 🎮 Features
- Generates a valid 9x9 Sudoku puzzle.
- Three difficulty levels:
  - **Easy (E)** → 63 clues
  - **Medium (M)** → 49 clues
  - **Hard (H)** → 31 clues
- Displays the Sudoku puzzle in the console with empty cells shown as `#`.

---

## 🛠️ Requirements
- Python 3.x (no external libraries required)

---

## ▶️ How to Run
1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run the script:
   ```bash
   python Sudoku.py
   ```
4. Choose difficulty:
   ```
   Enter the difficulty (E : easy, M : medium, H : hard):
   ```

---

## 🧩 Example Output
```
Welcome to Sudoku Generator
Enter the difficulty (E : easy, M : medium, H : hard): M

8 2 # | 4 7 # | 9 # 3
3 # # | # # 6 | # 5 2
# 6 4 | 5 # 2 | # 8 #

-----------------
2 8 7 | # # # | 1 # #
# # 5 | # # # | 6 # #
# # 6 | # # # | 4 2 8

-----------------
# 3 # | 7 # 4 | 2 6 #
5 4 # | 9 # # | # # 7
7 # 2 | # 6 5 | # 9 4
```

---

## 📌 Notes
- The puzzle generated is **always valid**.
- It may not always be **uniquely solvable** (classic Sudoku rules require uniqueness).
- You can expand this project by adding a Sudoku solver or a GUI.

---

## 📄 License
This project is open-source and free to use.
