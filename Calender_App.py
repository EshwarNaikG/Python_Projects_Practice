import tkinter as tk
from tkcalendar import Calendar

# -------- function --------
def get_date():
    selected_date = cal.get_date()
    result_label.config(text=f"Selected Date: {selected_date}")

# -------- main window --------
root = tk.Tk()
root.title("Simple Calendar App")
root.geometry("350x400")

title = tk.Label(root, text="Calendar App", font=("Arial", 16, "bold"))
title.pack(pady=10)

# -------- calendar widget --------
cal = Calendar(root, selectmode="day", date_pattern="dd-mm-yyyy")
cal.pack(pady=20)

# -------- button --------
btn = tk.Button(root, text="Get Date", command=get_date, width=20)
btn.pack(pady=10)

# -------- result label --------
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()