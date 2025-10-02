# 🏥 Medical Appointment Booking System

A simple **Python console-based system** to manage medical appointments.  
Users can add new appointments, view existing ones, and track appointment counts per doctor.

---

## ✨ Features
- Add new appointments with **date, time, and doctor name**  
- Prevents booking appointments in the **past**  
- Detects **double-booking** for the same doctor at the same date & time  
- Display all booked appointments in a clean format  
- Show appointment counts per doctor  
- User-friendly **menu system** with validation  

---

## 🛠️ Requirements
- Python 3.x  
- No external libraries required (only uses Python’s built-in `datetime` module)

---

## ▶️ How to Run
1. Clone this repository or copy the code into a file named `appointment_system.py`  
2. Run the program:
   ```bash
   python Clinic.py
   ```
3. Use the menu to manage appointments.

---

## 📋 Example Usage
```
Welcome to the Medical Appointment Booking System!
1. Add a New Appointment
2. Display Booked Appointments
3. Display Appointments Count per Doctor
4. Exit
```

### Sample Flow:
```
Enter date (YYYY-MM-DD): 2025-09-01
Enter time (HH:MM): 14:30
Enter doctor name: Dr. Smith
Appointment added successfully!

📅 Booked Appointments:
1. Date: 2025-09-01 | Time: 14:30 | Doctor: Dr. Smith
Total appointments: 1
```

---

## 📄 License
This project is open-source and free to use.
