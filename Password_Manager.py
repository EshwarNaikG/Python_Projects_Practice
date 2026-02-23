import tkinter as tk
import json

FILE = "passwords.json"

def save_password():
    site = site_entry.get()
    pwd = pass_entry.get()

    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except:
        data = {}

    data[site] = pwd

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

    status.config(text="Saved!")

root = tk.Tk()
root.title("Password Manager")

tk.Label(root, text="Website").pack()
site_entry = tk.Entry(root)
site_entry.pack()

tk.Label(root, text="Password").pack()
pass_entry = tk.Entry(root, show="*")
pass_entry.pack()

tk.Button(root, text="Save", command=save_password).pack(pady=5)

status = tk.Label(root, text="")
status.pack()

root.mainloop()