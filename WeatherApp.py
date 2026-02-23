import tkinter as tk
import requests
from datetime import datetime

API_KEY = "fc974bf5a87c5ccd6eb7a3630a789b7d"

# ---------------- AUTO LOCATION ----------------
def get_location():
    try:
        res = requests.get("http://ip-api.com/json/")
        data = res.json()
        return data.get("city", "")
    except:
        return ""

# ---------------- CURRENT WEATHER ----------------
def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)
    return res.json()

# ---------------- 5 DAY FORECAST ----------------
def get_forecast(city):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url)
    return res.json()

# ---------------- SEARCH HANDLER ----------------
def search_weather():
    city = city_entry.get().strip()
    if not city:
        return

    weather_data = get_weather(city)
    forecast_data = get_forecast(city)

    if weather_data.get("cod") != 200:
        result_label.config(text="City not found ❌")
        forecast_text.delete("1.0", tk.END)
        return

    # Current weather
    temp = weather_data["main"]["temp"]
    desc = weather_data["weather"][0]["description"]
    humidity = weather_data["main"]["humidity"]

    result_label.config(
        text=f"📍 {city}\n🌡 Temp: {temp}°C\n☁ {desc}\n💧 Humidity: {humidity}%"
    )

    # Forecast
    forecast_text.delete("1.0", tk.END)
    forecast_text.insert(tk.END, "📅 5-Day Forecast:\n\n")

    shown_dates = set()

    for item in forecast_data["list"]:
        dt_txt = item["dt_txt"]
        date = dt_txt.split()[0]

        # Show only one entry per day (around noon)
        if date not in shown_dates and "12:00:00" in dt_txt:
            shown_dates.add(date)

            temp = item["main"]["temp"]
            desc = item["weather"][0]["description"]

            formatted_date = datetime.strptime(date, "%Y-%m-%d").strftime("%d %b")

            forecast_text.insert(
                tk.END,
                f"{formatted_date} → {temp}°C, {desc}\n"
            )

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Advanced Weather App")
root.geometry("400x500")
root.resizable(False, False)

title = tk.Label(root, text="🌤 Weather App", font=("Arial", 18, "bold"))
title.pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 12), width=25)
city_entry.pack(pady=5)

search_btn = tk.Button(root, text="Search", command=search_weather)
search_btn.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 11), justify="left")
result_label.pack(pady=10)

forecast_text = tk.Text(root, height=15, width=45)
forecast_text.pack(pady=10)

# ---------------- AUTO LOAD LOCATION ----------------
auto_city = get_location()
city_entry.insert(0, auto_city)
search_weather()

root.mainloop()