# 📐 Shapes Calculator (Python)

This project provides a **Python class for calculating areas and perimeters** of common geometric shapes such as squares, rectangles, circles, and triangles.

---

## 🎯 Features
- Square: area and perimeter
- Rectangle: area and perimeter
- Circle: area (πr²) and perimeter (circumference)
- Triangle: area and perimeter

---

## 🛠️ Requirements
- Python 3.x  
- No external libraries required (uses only built-in `math` module)

---

## 📂 Project Structure
```
shapes.py       # Contains the Shapes class with static methods
main.py         # Example usage of Shapes class
```

---

## ▶️ How to Run
1. Clone or download this repository.
2. Make sure both `shapes.py` and `main.py` are in the same folder.
3. Run the example script:
   ```bash
   python main.py
   ```

---

## 🧮 Example Output
```text
Square Area: 25
Square Perimeter: 20
Rectangle Area: 24
Rectangle Perimeter: 20
Circle Area: 28.274333882308138
Circle Perimeter: 18.84955592153876
Triangle Area: 12.0
Triangle Perimeter: 12
```

---

## 📌 Notes
- The class methods are defined as **`@staticmethod`**, so they can be called without creating an object.
- Circle calculations use **π** from the `math` library.

---

## 📄 License
This project is open-source and free to use.
