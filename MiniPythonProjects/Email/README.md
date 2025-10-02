# 📧 Gmail Simulation in Python

A simple **Python console-based Gmail-like simulation**.  
This program allows users to create accounts, log in, sign out, and manage email-password combinations with built-in validation.

---

## ✨ Features
- ✅ Add new email accounts with **strong password validation**  
- ✅ Option to **auto-generate secure random passwords** (8–20 characters)  
- ✅ Login system with validation and error handling  
- ✅ Sign out functionality  
- ✅ Email format validation using regex  
- ✅ Password strength validation (must include at least 3 of: lowercase, uppercase, digits, punctuation)  

---

## 🛠️ Requirements
- Python 3.x  
- Built-in libraries only:  
  - `re` (Regex for email validation)  
  - `string` (Character sets for password generation)  
  - `random` (Random password generation)  

---

## ▶️ How to Run
1. Save the file as `gmail_simulation.py`  
2. Run the program:
   ```bash
   python Email.py
   ```
3. Follow the menu prompts.

---

## 📋 Example Usage
```
Welcome to Gmail
Please follow the instructions below:
1. Add email
2. Sign in
3. Sign out
4. Exit
```

### Adding an Email
```
Enter the email address: user@example.com
Do you want us to generate a random password for you? (y/n): y
Your generated password is: Xx3#t9!q
Email has been added successfully.
```

### Signing In
```
Enter the email address: user@example.com
Enter your password: Xx3#t9!q
You have been logged in successfully.
```

---

## 🔒 Password Rules
- Must be **8–20 characters long**  
- Must include at least **3 of 4 types**:
  - Lowercase letters
  - Uppercase letters
  - Digits
  - Punctuation  

---

## 📄 License
This project is open-source and free to use.
