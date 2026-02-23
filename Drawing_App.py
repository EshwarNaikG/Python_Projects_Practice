import tkinter as tk

def draw(event):
    x, y = event.x, event.y
    canvas.create_oval(x, y, x+3, y+3, fill="black")

root = tk.Tk()
root.title("Drawing App")

canvas = tk.Canvas(root, bg="white", width=500, height=400)
canvas.pack()

canvas.bind("<B1-Motion>", draw)

root.mainloop()