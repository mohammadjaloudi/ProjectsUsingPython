# 🌐 Mini Social Network (Python)

A simple **command-line social networking app** built with Python.
Users can **create profiles, add friends, post updates, send messages, and view posts/messages** interactively.

---

## 🎯 Features

* **Create user profiles** with a username.
* **Add friends** (mutual friendship).
* **Post updates** with privacy settings (`public` or `friends`).
* **Send messages** between users (stored for both sender and recipient).
* **View user posts** (shows only what you’re allowed to see).
* **View messages** from a specific user.
* **Menu-driven system** for easy navigation.

---

## 🛠️ Requirements

* Python 3.x
* No external libraries required (only built-in Python)

---

## ▶️ How to Run

1. Clone or download this repository.
2. Run the script:

   ```bash
   python MiniSocialNetworkSimulation.py
   ```

---

## 📂 Example Menu

```text
--- Mini Social Network ---
1. Create Profile
2. Add Friend
3. Post Update
4. Send Message
5. View User Posts
6. View Messages
7. Quit
```

---

## 📌 Example Usage

### 👤 Creating a Profile

```text
Enter your choice: 1
Enter username: Alice
Alice has been created.
```

### 👥 Adding a Friend

```text
Enter your choice: 2
Enter your username: Alice
Enter friend's username: Bob
Alice and Bob are now friends!
```

### 📝 Posting an Update

```text
Enter your choice: 3
Enter your username: Alice
Enter update: Hello, world!
Alice posted: Hello, world!
```

### ✉️ Sending a Message

```text
Enter your choice: 4
Enter sender's username: Alice
Enter recipient's username: Bob
Enter message: Hi Bob!
Alice sent a message to Bob: Hi Bob!
```

### 📜 Viewing User Posts

```text
Enter your choice: 5
Enter username: Alice
Enter your username: Bob
Alice's posts:
Hello, world!
```

### 📩 Viewing Messages

```text
Enter your choice: 6
Enter your username: Bob
Enter sender's username: Alice
Messages from Alice:
 - Hi Bob!
```

---

## 📄 License

This project is open-source and free to use.

