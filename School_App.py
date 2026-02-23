import tkinter as tk
from tkinter import messagebox
import sqlite3

# ---------- DATABASE ----------
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age TEXT,
    grade TEXT
)
""")
conn.commit()

# ---------- FUNCTIONS ----------
def add_student():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    if name == "" or age == "" or grade == "":
        messagebox.showwarning("Warning", "All fields required")
        return

    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
                   (name, age, grade))
    conn.commit()

    messagebox.showinfo("Success", "Student added")
    clear_fields()
    view_students()


def view_students():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)


def delete_student():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a student")
        return

    student = listbox.get(selected[0])
    cursor.execute("DELETE FROM students WHERE id=?", (student[0],))
    conn.commit()

    view_students()


def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    grade_entry.delete(0, tk.END)


# ---------- GUI ----------
root = tk.Tk()
root.title("School Management App")
root.geometry("500x500")

title = tk.Label(root, text="School Management System",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

# ----- form -----
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Age").grid(row=1, column=0, padx=5, pady=5)
age_entry = tk.Entry(frame)
age_entry.grid(row=1, column=1)

tk.Label(frame, text="Grade").grid(row=2, column=0, padx=5, pady=5)
grade_entry = tk.Entry(frame)
grade_entry.grid(row=2, column=1)

# ----- buttons -----
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Student", width=15,
          command=add_student).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Delete Student", width=15,
          command=delete_student).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="View Students", width=15,
          command=view_students).grid(row=0, column=2, padx=5)

# ----- listbox -----
listbox = tk.Listbox(root, width=60, height=15)
listbox.pack(pady=20)

view_students()

root.mainloop()