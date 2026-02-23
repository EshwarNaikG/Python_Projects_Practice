import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
import io
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

API_KEY = "fc974bf5a87c5ccd6eb7a3630a789b7d"

# ---------------- WEATHER FUNCTION ----------------
def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showerror("Error", "Please enter city name")
        return

    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] != "200":
            messagebox.showerror("Error", "City not found")
            return

        show_current_weather(data)
        show_forecast_chart(data)

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- CURRENT WEATHER ----------------
def show_current_weather(data):
    weather = data["list"][0]
    temp = weather["main"]["temp"]
    desc = weather["weather"][0]["description"]
    icon = weather["weather"][0]["icon"]

    temp_label.config(text=f"{temp}°C")
    desc_label.config(text=desc.title())

    # load icon
    icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
    icon_data = requests.get(icon_url).content
    img = Image.open(io.BytesIO(icon_data))
    img = img.resize((100, 100))
    photo = ImageTk.PhotoImage(img)
    icon_label.config(image=photo)
    icon_label.image = photo


# ---------------- FORECAST GRAPH ----------------
def show_forecast_chart(data):
    temps = []
    times = []

    for item in data["list"][:8]:
        temps.append(item["main"]["temp"])
        times.append(item["dt_txt"][11:16])

    fig.clear()
    ax = fig.add_subplot(111)
    ax.plot(times, temps)
    ax.set_title("Next Hours Forecast")
    ax.set_ylabel("Temperature °C")
    ax.tick_params(axis='x', rotation=45)

    canvas.draw()


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Advanced Weather Dashboard")
root.geometry("600x600")
root.configure(bg="#1e1e1e")

title = tk.Label(root, text="Weather Dashboard", font=("Arial", 20, "bold"), bg="#1e1e1e", fg="white")
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=10)

search_btn = tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather)
search_btn.pack(pady=5)

icon_label = tk.Label(root, bg="#1e1e1e")
icon_label.pack()

temp_label = tk.Label(root, font=("Arial", 28, "bold"), bg="#1e1e1e", fg="white")
temp_label.pack()

desc_label = tk.Label(root, font=("Arial", 14), bg="#1e1e1e", fg="white")
desc_label.pack(pady=5)

# Matplotlib Figure
fig = plt.Figure(figsize=(5, 3), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(pady=20)

root.mainloop()