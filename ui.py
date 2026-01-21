import tkinter as tk
import threading
import os
from PIL import Image, ImageTk

from config import APP_TITLE, APP_AUTHOR, MAHARASHTRA_CITIES
from weather_service import fetch_weather
from utils import get_current_timestamp


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def asset_path(name):
    return os.path.join(BASE_DIR, "assets", name)


def get_weather_emoji(desc):
    d = desc.lower()
    if any(w in d for w in ["thunder", "storm"]):
        return "⛈️"
    if any(w in d for w in ["rain", "drizzle", "shower"]):
        return "🌧️"
    if "cloud" in d:
        return "☁️"
    if any(w in d for w in ["fog", "mist", "smoke", "haze"]):
        return "🌫️"
    if any(w in d for w in ["clear", "sun"]):
        return "☀️"
    return "🌡️"


def get_background_image(desc):
    d = desc.lower()

    if any(w in d for w in ["thunder", "storm"]):
        return asset_path("storm.png")

    if any(w in d for w in ["rain", "drizzle", "shower"]):
        return asset_path("rain.png")

    if any(w in d for w in ["cloud", "overcast"]):
        return asset_path("cloudy.png")

    if any(w in d for w in ["fog", "mist", "smoke", "haze"]):
        return asset_path("mist.png")

    if any(w in d for w in ["clear", "sun"]):
        return asset_path("clear.png")

    return asset_path("default.png")


def start_app():
    root = tk.Tk()
    root.title(APP_TITLE)
    root.geometry("900x600")
    root.minsize(800, 520)

    # ---------- Background ----------
    bg_label = tk.Label(root)
    bg_label.place(relx=0, rely=0, relwidth=1, relheight=1)

    current_bg = {"path": None}
    last_size = {"w": 0, "h": 0}

    def set_background(path):
        w, h = root.winfo_width(), root.winfo_height()
        if w < 10 or h < 10:
            return

        if (
            last_size["w"] == w
            and last_size["h"] == h
            and current_bg["path"] == path
        ):
            return

        last_size["w"], last_size["h"] = w, h
        current_bg["path"] = path

        img = Image.open(path).resize((w, h), Image.LANCZOS)
        bg = ImageTk.PhotoImage(img)
        bg_label.config(image=bg)
        bg_label.image = bg

    def on_resize(event):
        if event.widget is root and current_bg["path"]:
            root.after(120, lambda: set_background(current_bg["path"]))

    root.bind("<Configure>", on_resize)
    # ---------- Overlay Panel ----------
    PANEL_BG = "#1e1e2f"

    panel = tk.Frame(bg_label, bg=PANEL_BG)
    panel.place(relx=0.5, rely=0.48, anchor="center",
                width=440, height=400)

    # ---------- Header ----------
    tk.Label(
        panel,
        text="Weather",
        font=("Segoe UI", 26, "bold"),
        fg="white",
        bg=PANEL_BG
    ).place(relx=0.5, rely=0.08, anchor="center")

    tk.Label(
        panel,
        text="Maharashtra Weather (Real-time)",
        font=("Segoe UI", 11),
        fg="#dddddd",
        bg=PANEL_BG
    ).place(relx=0.5, rely=0.15, anchor="center")

    # ---------- City selector ----------
    city_var = tk.StringVar(value="Mumbai")

    city_entry = tk.Entry(
        panel,
        textvariable=city_var,
        font=("Segoe UI", 11),
        fg="white",
        bg="#2a2a3d",
        insertbackground="white",
        relief="flat",
        justify="center"
    )
    city_entry.place(relx=0.47, rely=0.26, anchor="center",
                     width=240, height=34)

    city_menu = tk.Menu(panel, tearoff=0, bg="#2a2a3d", fg="white")

    def select_city(city):
        city_var.set(city)
        load_weather()

    for city in MAHARASHTRA_CITIES:
        city_menu.add_command(
            label=city,
            command=lambda c=city: select_city(c)
        )

    def open_city_menu():
        city_menu.tk_popup(
            city_entry.winfo_rootx(),
            city_entry.winfo_rooty() + city_entry.winfo_height()
        )

    tk.Button(
        panel,
        text="▼",
        font=("Segoe UI", 10),
        bg="#2a2a3d",
        fg="white",
        relief="flat",
        cursor="hand2",
        command=open_city_menu
    ).place(relx=0.86, rely=0.26, anchor="center",
            width=32, height=34)

    # ---------- Weather info ----------
    temp_label = tk.Label(
        panel,
        text="--°",
        font=("Segoe UI", 52, "bold"),
        fg="white",
        bg=PANEL_BG
    )
    temp_label.place(relx=0.5, rely=0.46, anchor="center")

    condition_label = tk.Label(
        panel,
        text="Loading weather...",
        font=("Segoe UI", 14),
        fg="#eeeeee",
        bg=PANEL_BG
    )
    condition_label.place(relx=0.5, rely=0.57, anchor="center")

    feels_label = tk.Label(
        panel,
        text="",
        font=("Segoe UI", 11),
        fg="#cccccc",
        bg=PANEL_BG
    )
    feels_label.place(relx=0.5, rely=0.64, anchor="center")

    updated_label = tk.Label(
        panel,
        text="Last updated: --",
        font=("Segoe UI", 10),
        fg="#aaaaaa",
        bg=PANEL_BG
    )
    updated_label.place(relx=0.5, rely=0.71, anchor="center")

    # ---------- Weather logic ----------
    def load_weather():
        def task():
            data = fetch_weather(city_var.get())

            def update_ui():
                if not data:
                    condition_label.config(text="Weather unavailable")
                    return

                desc = data["desc"]
                emoji = get_weather_emoji(desc)
                bg_path = get_background_image(desc)

                set_background(bg_path)

                temp_label.config(text=f"{emoji} {int(data['temp'])}°")
                condition_label.config(text=desc)
                feels_label.config(text=f"Feels like {int(data['feels'])}°")
                updated_label.config(
                    text=f"Last updated: {get_current_timestamp()}"
                )

            root.after(0, update_ui)

        threading.Thread(target=task, daemon=True).start()

    # ---------- Refresh ----------
    tk.Button(
        panel,
        text="Refresh",
        command=load_weather,
        font=("Segoe UI", 11, "bold"),
        bg="#6c63ff",
        fg="white",
        activebackground="#5a52d4",
        relief="flat",
        padx=28,
        pady=10,
        cursor="hand2"
    ).place(relx=0.5, rely=0.83, anchor="center")

    # ---------- Footer ----------
    tk.Label(
        bg_label,
        text=f"Made by {APP_AUTHOR} | Data source: OpenWeatherMap",
        font=("Segoe UI", 9),
        fg="#dddddd",
        bg=PANEL_BG
    ).place(relx=0.5, rely=0.95, anchor="center")

    # ---------- Initial load ----------
    root.after(600, load_weather)
    root.mainloop()
