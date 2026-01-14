import tkinter as tk
from tkinter import messagebox

# ---------------- DATA ----------------
users = {
    "teacher": {"password": "teach123", "role": "teacher"},
    "admin": {"password": "admin123", "role": "management"}
}

students = {}      # {id: {"name": name, "phone": phone}}
attendance = {}    # {id: {date: status}}

# ---------------- LOGIN ----------------
def login():
    user = username_entry.get()
    pwd = password_entry.get()

    if user in users and users[user]["password"] == pwd:
        role = users[user]["role"]
        login_window.destroy()
        if role == "teacher":
            teacher_window()
        else:
            management_window()
    else:
        messagebox.showerror("Error", "Invalid Login")

# ---------------- MANAGEMENT ----------------
def add_student():
    sid = sid_entry.get()
    name = name_entry.get()
    phone = phone_entry.get()

    if sid in students:
        messagebox.showerror("Error", "Student already exists")
        return

    students[sid] = {"name": name, "phone": phone}
    attendance[sid] = {}
    messagebox.showinfo("Success", "Student Added")

def view_reports():
    report = ""
    for sid, info in students.items():
        total = len(attendance[sid])
        present = sum(1 for s in attendance[sid].values() if s == "P")
        percent = (present / total * 100) if total else 0
        report += f"{info['name']} (ID:{sid}) → {percent:.2f}%\n"

    messagebox.showinfo("Attendance Report", report if report else "No data")

def management_window():
    win = tk.Tk()
    win.title("Management Panel")
    win.geometry("300x300")

    tk.Label(win, text="Add Student").pack()

    global sid_entry, name_entry, phone_entry
    sid_entry = tk.Entry(win)
    name_entry = tk.Entry(win)
    phone_entry = tk.Entry(win)

    sid_entry.pack()
    name_entry.pack()
    phone_entry.pack()

    tk.Button(win, text="Add Student", command=add_student).pack(pady=5)
    tk.Button(win, text="View Reports", command=view_reports).pack(pady=5)
    tk.Button(win, text="Logout", command=win.destroy).pack(pady=5)

    win.mainloop()

# ---------------- TEACHER ----------------
def send_sms(phone, message):
    print(f"SMS to {phone}: {message}")

def mark_attendance():
    date = date_entry.get()

    for sid, info in students.items():
        status = messagebox.askyesno(
            "Attendance",
            f"Is {info['name']} present?"
        )
        attendance[sid][date] = "P" if status else "A"

        msg = f"Your child {info['name']} is {'Present' if status else 'Absent'} on {date}"
        send_sms(info["phone"], msg)

    messagebox.showinfo("Done", "Attendance marked & SMS sent")

def teacher_window():
    win = tk.Tk()
    win.title("Teacher Panel")
    win.geometry("300x200")

    tk.Label(win, text="Date (DD-MM-YYYY)").pack()
    global date_entry
    date_entry = tk.Entry(win)
    date_entry.pack()

    tk.Button(win, text="Mark Attendance", command=mark_attendance).pack(pady=10)
    tk.Button(win, text="Logout", command=win.destroy).pack()

    win.mainloop()

# ---------------- MAIN LOGIN WINDOW ----------------
login_window = tk.Tk()
login_window.title("School Attendance System")
login_window.geometry("300x200")

tk.Label(login_window, text="Username").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()

tk.Label(login_window, text="Password").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()

tk.Button(login_window, text="Login", command=login).pack(pady=10)

login_window.mainloop()
