import tkinter as tk

# ---------- functions ----------
def increase():
    global count
    count += 1
    label.config(text=str(count))

def decrease():
    global count
    count -= 1
    label.config(text=str(count))

def reset():
    global count
    count = 0
    label.config(text=str(count))

# ---------- main window ----------
root = tk.Tk()
root.title("Simple Counter App")
root.geometry("300x250")

count = 0

# ---------- UI ----------
title = tk.Label(root, text="Counter App", font=("Arial", 18, "bold"))
title.pack(pady=10)

label = tk.Label(root, text="0", font=("Arial", 40))
label.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

inc_btn = tk.Button(btn_frame, text="Increase", width=10, command=increase)
inc_btn.grid(row=0, column=0, padx=5)

dec_btn = tk.Button(btn_frame, text="Decrease", width=10, command=decrease)
dec_btn.grid(row=0, column=1, padx=5)

reset_btn = tk.Button(root, text="Reset", width=22, command=reset)
reset_btn.pack(pady=10)

root.mainloop()