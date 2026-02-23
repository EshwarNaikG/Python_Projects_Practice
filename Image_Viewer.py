import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

def open_image():
    path = filedialog.askopenfilename()
    if path:
        img = Image.open(path)
        img = img.resize((300, 300))
        photo = ImageTk.PhotoImage(img)
        label.config(image=photo)
        label.image = photo

root = tk.Tk()
root.title("Image Viewer")

btn = tk.Button(root, text="Open Image", command=open_image)
btn.pack()

label = tk.Label(root)
label.pack()

root.mainloop()