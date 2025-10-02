from datetime import datetime

def display_menu():
    print("\nWelcome to the Medical Appointment Booking System!")
    print("1. Add a New Appointment")
    print("2. Display Booked Appointments")
    print("3. Display Appointments Count per Doctor")
    print("4. Exit")

def is_valid_time(date, time):
    try:
        curr = datetime.strptime(date + " " + time, "%Y-%m-%d %H:%M")
        if curr < datetime.now():
            return False
        return True
    except ValueError:
        return False

def add_appointment():
    date = input("Enter date (YYYY-MM-DD): ").strip()
    time = input("Enter time (HH:MM): ").strip()
    doctor = input("Enter doctor name: ").strip()

    if not is_valid_time(date, time):
        print("Invalid time. Please enter a time in the future.")
        return
    
    appointment = {
        "date" : date,
        "time" : time,
        "doctor" : doctor
    }
    appointments.append(appointment)
    print("Appointment added successfully!")

def display_appointments():
    if not appointments:
        print("No appointments found.")
        return
    for num, appointment in enumerate(appointments, 1):
        print(f"{num}. Date: {appointment['date']}, Time: {appointment['time']}, Doctor: {appointment['doctor']}\n")

    print(f"Total appointments: {len(appointments)}")

def display_count_per_doctor():
    if not appointments:
        print("No appointments found.")
        return
    
    count_per_doctor = {}
    for appointment in appointments:
        doctor = appointment['doctor']
        if doctor in count_per_doctor:
            count_per_doctor[doctor] += 1
        else:
            count_per_doctor[doctor] = 1
    
    for doctor, count in count_per_doctor.items():
        print(f"Doctor: {doctor}, Count: {count}")

appointments = []

while True:
    display_menu()
    choice = input("Enter your choice: ").strip()
    try:
        choice = int(choice)
        match choice:
            case 1:
                add_appointment()
            case 2:
                display_appointments()
            case 3:
                display_count_per_doctor()
            case 4:
                print("Thank you for using the Medical Appointment Booking System!")
                break
            case _:
                print("Invalid choice. Please enter a number between 1 and 4.")
                continue
    except ValueError:
        print("Invalid Input!")
        continue
