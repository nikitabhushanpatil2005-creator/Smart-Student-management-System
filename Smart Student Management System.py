import tkinter as tk
from tkinter import ttk, messagebox

students = []

root = tk.Tk()
root.title("Student Management System")
root.geometry("900x550")
root.configure(bg="#D6EAF8")

# ---------- FUNCTIONS ----------

def calculate_grade(percent):
    if percent >= 80:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 40:
        return "C"
    else:
        return "Fail"


def login():
    if username_entry.get() == "admin" and password_entry.get() == "1234":
        login_frame.pack_forget()
        insert_frame.pack(fill="both", expand=True)
    else:
        messagebox.showerror("Login Error", "Invalid Username or Password")


def show_insert():
    result_frame.pack_forget()
    display_frame.pack_forget()
    search_frame.pack_forget()
    insert_frame.pack(fill="both", expand=True)


def show_display():
    result_frame.pack_forget()
    insert_frame.pack_forget()
    search_frame.pack_forget()
    display_frame.pack(fill="both", expand=True)
    load_data()


def show_search():
    result_frame.pack_forget()
    insert_frame.pack_forget()
    display_frame.pack_forget()
    search_frame.pack(fill="both", expand=True)


def clear_fields():
    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    sub1_entry.delete(0, tk.END)
    sub2_entry.delete(0, tk.END)
    sub3_entry.delete(0, tk.END)


def add_student():
    roll = roll_entry.get()
    name = name_entry.get()

    try:
        s1 = int(sub1_entry.get())
        s2 = int(sub2_entry.get())
        s3 = int(sub3_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid marks")
        return

    total = s1 + s2 + s3
    percent = total / 3
    grade = calculate_grade(percent)

    students.append((roll, name, s1, s2, s3, total, round(percent, 2), grade))

    clear_fields()


def load_data():
    for i in tree.get_children():
        tree.delete(i)

    for student in students:
        tree.insert("", tk.END, values=student)


def delete_student():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning", "Select student")
        return

    for item in selected:
        values = tree.item(item)["values"]

        for student in students:
            if list(student) == values:
                students.remove(student)
                break

        tree.delete(item)


def show_topper():
    if not students:
        result_label.config(text="No data available")
        result_frame.pack(pady=10)
        return

    topper = max(students, key=lambda x: x[5])

    result_text = (
        f"🏆 TOPPER\n\n"
        f"Roll No: {topper[0]}\n"
        f"Name: {topper[1]}\n"
        f"Total: {topper[5]}\n"
        f"Percentage: {topper[6]}%\n"
        f"Grade: {topper[7]}"
    )

    result_label.config(text=result_text)
    result_frame.pack(pady=10)


def count_students():
    total = len(students)

    result_text = (
        f"📊 TOTAL STUDENTS\n\n"
        f"👨‍🎓 Students Count: {total}"
    )

    result_label.config(text=result_text)
    result_frame.pack(pady=10)


def sort_students():
    students.sort(key=lambda x: x[5], reverse=True)
    load_data()


def search_student():
    roll = search_entry.get()

    for student in students:
        if student[0] == roll:
            result_text = (
                f"🔍 STUDENT FOUND\n\n"
                f"Roll No: {student[0]}\n"
                f"Name: {student[1]}\n"
                f"Total: {student[5]}\n"
                f"Percentage: {student[6]}%\n"
                f"Grade: {student[7]}"
            )

            result_label.config(text=result_text)
            result_frame.pack(pady=10)
            return

    result_label.config(text="❌ Student not found")
    result_frame.pack(pady=10)

# ---------- LOGIN PAGE ----------

login_frame = tk.Frame(root, bg="#AED6F1")

tk.Label(login_frame, text="Student Management Login",
         font=("Arial", 22, "bold"), bg="#AED6F1").pack(pady=40)

login_box = tk.Frame(login_frame, bg="#AED6F1")
login_box.pack()

tk.Label(login_box, text="Username", bg="#AED6F1").grid(row=0, column=0, padx=10, pady=10)
username_entry = tk.Entry(login_box)
username_entry.grid(row=0, column=1)

tk.Label(login_box, text="Password", bg="#AED6F1").grid(row=1, column=0, padx=10, pady=10)
password_entry = tk.Entry(login_box, show="*")
password_entry.grid(row=1, column=1)

tk.Button(login_frame, text="Login", width=15,
          bg="#3498DB", fg="white", command=login).pack(pady=20)

# ---------- INSERT PAGE ----------

insert_frame = tk.Frame(root, bg="#D4E6F1")

tk.Label(insert_frame, text="Enter Student Information",
         font=("Arial", 20, "bold"), bg="#D4E6F1").pack(pady=20)

form_insert = tk.Frame(insert_frame, bg="#D4E6F1")
form_insert.pack()

tk.Label(form_insert, text="Roll No", bg="#D4E6F1").grid(row=0, column=0, padx=10, pady=10)
roll_entry = tk.Entry(form_insert)
roll_entry.grid(row=0, column=1)

tk.Label(form_insert, text="Name", bg="#D4E6F1").grid(row=1, column=0, padx=10, pady=10)
name_entry = tk.Entry(form_insert)
name_entry.grid(row=1, column=1)

tk.Label(form_insert, text="Subject 1", bg="#D4E6F1").grid(row=2, column=0, padx=10, pady=10)
sub1_entry = tk.Entry(form_insert)
sub1_entry.grid(row=2, column=1)

tk.Label(form_insert, text="Subject 2", bg="#D4E6F1").grid(row=3, column=0, padx=10, pady=10)
sub2_entry = tk.Entry(form_insert)
sub2_entry.grid(row=3, column=1)

tk.Label(form_insert, text="Subject 3", bg="#D4E6F1").grid(row=4, column=0, padx=10, pady=10)
sub3_entry = tk.Entry(form_insert)
sub3_entry.grid(row=4, column=1)

btn_insert = tk.Frame(insert_frame, bg="#D4E6F1")
btn_insert.pack(pady=20)

tk.Button(btn_insert, text="Insert", width=12, bg="#3498DB", fg="white", command=add_student).grid(row=0, column=0, padx=10)
tk.Button(btn_insert, text="Clear", width=12, bg="#F39C12", fg="white", command=clear_fields).grid(row=0, column=1, padx=10)
tk.Button(btn_insert, text="View Students", width=15, bg="#2ECC71", fg="white", command=show_display).grid(row=0, column=2, padx=10)
tk.Button(btn_insert, text="Search Student", width=15, bg="#9B59B6", fg="white", command=show_search).grid(row=0, column=3, padx=10)

# ---------- DISPLAY PAGE ----------

display_frame = tk.Frame(root, bg="#D6EAF8")

tk.Label(display_frame, text="Student Records",
         font=("Arial", 20, "bold"), bg="#D6EAF8").pack(pady=20)

columns = ("Roll", "Name", "Sub1", "Sub2", "Sub3", "Total", "Percentage", "Grade")

tree = ttk.Treeview(display_frame, columns=columns, show="headings", height=10)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack()

btn_display = tk.Frame(display_frame, bg="#D6EAF8")
btn_display.pack(pady=20)

tk.Button(btn_display, text="Delete", width=12, bg="#E74C3C", fg="white", command=delete_student).grid(row=0, column=0, padx=5)
tk.Button(btn_display, text="Topper", width=12, bg="#27AE60", fg="white", command=show_topper).grid(row=0, column=1, padx=5)
tk.Button(btn_display, text="Total Students", width=12, bg="#5DADE2", fg="white", command=count_students).grid(row=0, column=2, padx=5)
tk.Button(btn_display, text="Sort Marks", width=12, bg="#F4D03F", command=sort_students).grid(row=0, column=3, padx=5)
tk.Button(btn_display, text="Back", width=12, bg="#3498DB", fg="white", command=show_insert).grid(row=0, column=4, padx=5)

# ---------- SEARCH PAGE ----------

search_frame = tk.Frame(root, bg="#D4E6F1")

tk.Label(search_frame, text="Search Student",
         font=("Arial", 20, "bold"), bg="#D4E6F1").pack(pady=40)

search_box = tk.Frame(search_frame, bg="#D4E6F1")
search_box.pack()

tk.Label(search_box, text="Enter Roll No:", bg="#D4E6F1").grid(row=0, column=0, padx=10)

search_entry = tk.Entry(search_box)
search_entry.grid(row=0, column=1, padx=10)

tk.Button(search_box, text="Search", command=search_student).grid(row=0, column=2, padx=10)

tk.Button(search_frame, text="Back", command=show_insert).pack(pady=20)

# ---------- RESULT DISPLAY ----------

result_frame = tk.Frame(root, bg="#D5F5E3", bd=2, relief="ridge")

tk.Label(result_frame, text="Result",
         font=("Arial", 16, "bold"),
         bg="#D5F5E3",
         fg="#1E8449").pack(pady=5)

result_label = tk.Label(result_frame,
                        text="",
                        font=("Arial", 12),
                        bg="#D5F5E3",
                        justify="left")
result_label.pack(pady=10)

# ---------- START APP ----------

login_frame.pack(fill="both", expand=True)

root.mainloop()