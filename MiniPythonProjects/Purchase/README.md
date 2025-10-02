# 🛒 Inventory Purchase System (Python)

A simple **command-line shopping system** built with Python.
Users can **purchase items, check availability, and calculate the total cost**.
Includes a **custom exception (`InsufficientInventoryError`)** for handling errors gracefully.

---

## 🎯 Features

* Predefined inventory of items with **names, prices, and available quantities**.
* Users can **purchase items** by entering their name and quantity.
* Input validation for:

  * Invalid item names
  * Non-integer quantities
  * Negative quantities
  * Insufficient stock
* Keeps track of all purchased items.
* Calculates the **total cost** at checkout.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python PurchaseManagementSystem.py
   ```

---

## 📂 Example Usage

### 🛍️ Shopping

```text
Here are our available items with their prices:
Laptop: 25000 EGP (Available: 12)
Mouse: 500 EGP (Available: 50)
Keyboard: 1200 EGP (Available: 30)
Monitor: 8500 EGP (Available: 20)

Enter the item you wish to purchase (or type 'done' to finish selection): Laptop
Enter the quantity for Laptop: 2

Enter the item you wish to purchase (or type 'done' to finish selection): Mouse
Enter the quantity for Mouse: 3
```

### ⚠️ Handling Errors

```text
Enter the item you wish to purchase (or type 'done' to finish selection): Monitor
Enter the quantity for Monitor: 25
Invalid item quantity. Please choose from the available quantities.
```

### ✅ Checkout

```text
Enter the item you wish to purchase (or type 'done' to finish selection): Done
Total cost of your purchase: 52600 EGP
```

---

## 📄 License

This project is open-source and free to use.
