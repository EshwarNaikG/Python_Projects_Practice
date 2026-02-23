import tkinter as tk
from time import strftime

def update_time():
    current = strftime("%H:%M:%S %p")
    label.config(text=current)
    label.after(1000, update_time)

root = tk.Tk()
root.title("Digital Clock")
root.geometry("300x150")

label = tk.Label(root, font=("Arial", 30), fg="blue")
label.pack(expand=True)

update_time()
root.mainloop()