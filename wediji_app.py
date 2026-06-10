import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import pytz
import requests
from jdatetime import datetime as jdatetime


class UnifiedApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("NEO DASHBOARD PRO")
        self.window.geometry("1150x650")
        self.window.configure(bg="#0a0f1a")
        self.window.resizable(False, False)

        self.API_KEY = "API_KEY"

        # =========================
        # STATE
        # =========================
        self.unit = "metric"  # metric / imperial

        # =========================
        # ROOT CONTAINER
        # =========================
        self.root = tk.Frame(self.window, bg="#0a0f1a")
        self.root.pack(fill="both", expand=True, padx=25, pady=25)

        # =========================
        # LEFT - CLOCK CARD
        # =========================
        self.clock_card = tk.Frame(self.root, bg="#111a2b", bd=0, highlightthickness=0)
        self.clock_card.pack(side="left", fill="both", expand=True, padx=(0, 15))

        tk.Label(
            self.clock_card,
            text="WORLD CLOCK",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#111a2b"
        ).pack(pady=25)

        self.usa_clock = tk.Label(
            self.clock_card,
            font=("Consolas", 34, "bold"),
            fg="#00ffb3",
            bg="#111a2b"
        )
        self.usa_clock.pack(pady=10)

        self.iran_clock = tk.Label(
            self.clock_card,
            font=("Consolas", 30, "bold"),
            fg="#00d4ff",
            bg="#111a2b"
        )
        self.iran_clock.pack(pady=10)

        self.date_label = tk.Label(
            self.clock_card,
            font=("Arial", 12),
            fg="#9aa4b2",
            bg="#111a2b"
        )
        self.date_label.pack(pady=30)

        # =========================
        # RIGHT - WEATHER CARD
        # =========================
        self.weather_card = tk.Frame(self.root, bg="#111a2b")
        self.weather_card.pack(side="right", fill="both", expand=True, padx=(15, 0))

        tk.Label(
            self.weather_card,
            text="WEATHER CENTER",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#111a2b"
        ).pack(pady=25)

        # CITY INPUT
        self.city_entry = tk.Entry(
            self.weather_card,
            font=("Arial", 14),
            bg="#0a0f1a",
            fg="white",
            insertbackground="white",
            relief="flat",
            width=25
        )
        self.city_entry.pack(ipady=8, pady=10)

        # QUICK CITIES (MODERN BUTTON ROW)
        city_row = tk.Frame(self.weather_card, bg="#111a2b")
        city_row.pack(pady=10)

        self.cities = ["Tehran", "London", "Berlin", "New York"]

        for c in self.cities:
            tk.Button(
                city_row,
                text=c,
                command=lambda x=c: self.quick_city(x),
                bg="#1b263b",
                fg="white",
                relief="flat",
                activebackground="#00d4ff",
                activeforeground="black",
                padx=10,
                pady=4
            ).pack(side="left", padx=5)

        # UNIT SWITCH
        unit_row = tk.Frame(self.weather_card, bg="#111a2b")
        unit_row.pack(pady=10)

        tk.Button(
            unit_row,
            text="Celsius °C",
            command=lambda: self.set_unit("metric"),
            bg="#00ffb3",
            fg="black",
            relief="flat",
            padx=15
        ).pack(side="left", padx=5)

        tk.Button(
            unit_row,
            text="Fahrenheit °F",
            command=lambda: self.set_unit("imperial"),
            bg="#ffb300",
            fg="black",
            relief="flat",
            padx=15
        ).pack(side="left", padx=5)

# SEARCH BUTTON (PRIMARY CTA)
        tk.Button(
            self.weather_card,
            text="GET WEATHER",
            command=self.get_weather,
            bg="#00d4ff",
            fg="black",
            font=("Arial", 12, "bold"),
            relief="flat",
            padx=25,
            pady=6
        ).pack(pady=15)

        # RESULT CARD (GLASS STYLE)
        self.result_card = tk.Frame(self.weather_card, bg="#0a0f1a")
        self.result_card.pack(fill="both", expand=True, padx=15, pady=15)

        self.result = tk.Label(
            self.result_card,
            text="Search a city to start...",
            font=("Consolas", 14),
            fg="#d0d7de",
            bg="#0a0f1a",
            justify="left"
        )
        self.result.pack(pady=20)

        # START LOOP
        self.update_clock()

    # =========================
    # CLOCK SYSTEM
    # =========================
    def update_clock(self):
        usa = pytz.timezone("America/New_York")
        iran = pytz.timezone("Asia/Tehran")

        usa_t = datetime.now(usa)
        iran_t = datetime.now(iran)

        self.usa_clock.config(text=usa_t.strftime("%I:%M:%S %p"))
        self.iran_clock.config(text=iran_t.strftime("%H:%M:%S"))

        sh = jdatetime.now()

        self.date_label.config(
            text=f"{usa_t.strftime('%Y-%m-%d')}  |  Shamsi: {sh.strftime('%Y-%m-%d')}"
        )

        self.window.after(1000, self.update_clock)

    # =========================
    # WEATHER SYSTEM
    # =========================
    def get_weather(self):
        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning("Missing Input", "Please enter a city")
            return

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.API_KEY}&units={self.unit}"

        try:
            self.result.config(text="Loading...")

            r = requests.get(url)
            data = r.json()

            if r.status_code == 200:
                temp_symbol = "°C" if self.unit == "metric" else "°F"

                text = (
                    f"City: {data['name']} ({data['sys']['country']})\n\n"
                    f"Temperature: {data['main']['temp']}{temp_symbol}\n"
                    f"Feels Like: {data['main']['feels_like']}{temp_symbol}\n"
                    f"Condition: {data['weather'][0]['description'].title()}\n"
                    f"Humidity: {data['main']['humidity']}%\n"
                    f"Wind Speed: {data['wind']['speed']}"
                )

                self.result.config(text=text)
            else:
                self.result.config(text="")
                messagebox.showerror("API Error", data.get("message", "Unknown error"))

        except Exception as e:
            self.result.config(text="")
            messagebox.showerror("Connection Error", str(e))

    # =========================
    # HELPERS
    # =========================
    def set_unit(self, unit):
        self.unit = unit

    def quick_city(self, city):
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, city)
        self.get_weather()

    # =========================
    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    app = UnifiedApp()
    app.run()