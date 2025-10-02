from datetime import datetime

date = input("Enter birthday date (DD-MM-YYYY): ")

curr_date = datetime.now()
try:
    date_time = datetime.strptime(date, "%d-%m-%Y")
    if date_time > curr_date:
        print("Still didn't born yet")
    else:
        days_diff = (curr_date - date_time).days

        y_age = int(days_diff // 365.25)
        remaining_days = days_diff % 365.25
        m_age = int(remaining_days // 30.44)
        d_age = int(remaining_days % 30.44)

        print(f"You are {y_age} years, {m_age} months, and {d_age} days old")
except ValueError:
    print("Wrong date format. Please use DD-MM-YYYY")
