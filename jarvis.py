# ==============================
# JARVIS ULTIMATE ASSISTANT v1
# Single-file Python Desktop Assistant
# ==============================

import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import json
import threading
import tkinter as tk
import subprocess
import time
import random
from datetime import datetime

# -----------------------------
# SETTINGS
# -----------------------------
WAKE_WORD = "jarvis"
MEMORY_FILE = "jarvis_memory.json"

# -----------------------------
# VOICE ENGINE
# -----------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 175)
engine.setProperty("volume", 1.0)

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

# -----------------------------
# MEMORY SYSTEM
# -----------------------------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

memory = load_memory()

# -----------------------------
# APP PATHS (EDIT IF NEEDED)
# -----------------------------
apps = {
    "discord": r"C:\Users\%USERNAME%\AppData\Local\Discord\Update.exe --processStart Discord.exe",
    "spotify": r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
    "fortnite": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping.exe",
    "steam": r"C:\Program Files (x86)\Steam\Steam.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad": "notepad.exe",
    "calculator": "calc.exe"
}

# -----------------------------
# LISTEN
# -----------------------------
listener = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:
            listener.adjust_for_ambient_noise(source, duration=0.2)
            audio = listener.listen(source)
            command = listener.recognize_google(audio)
            print("You:", command)
            return command.lower()
    except:
        return ""

# -----------------------------
# HELPERS
# -----------------------------
def open_app(name):
    if name in apps:
        os.system(apps[name])
        return f"Opening {name}"
    return "App not found."

def get_time():
    return datetime.now().strftime("It is %H:%M")

def get_date():
    return datetime.now().strftime("Today is %A %d %B %Y")

def joke():
    jokes = [
        "Why did the computer get cold? It left its Windows open.",
        "I would tell you a joke about coding, but it has too many bugs.",
        "Why was the phone wearing glasses? It lost its contacts."
    ]
    return random.choice(jokes)

# -----------------------------
# COMMAND SYSTEM
# -----------------------------
def process(command):
    global memory

    # TIME / DATE
    if "time" in command:
        return get_time()

    if "date" in command:
        return get_date()

    # OPEN APPS
    if "open" in command:
        for app in apps:
            if app in command:
                return open_app(app)

    # WEBSITES
    if "youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    if "google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    if "github" in command:
        webbrowser.open("https://github.com")
        return "Opening GitHub"

    # SEARCH
    if "search for" in command:
        query = command.replace("search for", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching for {query}"

    # MEMORY
    if "remember" in command:
        note = command.replace("remember", "").strip()
        memory[str(datetime.now())] = note
        save_memory()
        return "I remembered that."

    if "what do you remember" in command:
        if memory:
            return str(memory)
        return "I don't remember anything yet."

    # SYSTEM
    if "shutdown pc" in command:
        os.system("shutdown /s /t 1")
        return "Shutting down computer."

    if "restart pc" in command:
        os.system("shutdown /r /t 1")
        return "Restarting computer."

    # FUN
    if "joke" in command:
        return joke()

    if "hello" in command:
        return "Hello boss."

    if "who are you" in command:
        return "I am Jarvis, your personal AI assistant."

    if "stop listening" in command:
        return "shutdown"

    return "I did not understand that command."

# -----------------------------
# CORE LOOP
# -----------------------------
def jarvis_loop():
    speak("Jarvis online.")

    while True:
        text = listen()

        if WAKE_WORD in text:
            speak("Yes?")
            command = listen()

            if command:
                result = process(command)

                if result == "shutdown":
                    speak("Going offline.")
                    os._exit(0)

                speak(result)

        time.sleep(0.1)

# -----------------------------
# FLOATING GUI ORB
# -----------------------------
def gui():
    root = tk.Tk()
    root.geometry("170x170")
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.config(bg="black")

    canvas = tk.Canvas(root, width=170, height=170, bg="black", highlightthickness=0)
    canvas.pack()

    orb = canvas.create_oval(40, 40, 130, 130, fill="#6a0dad")

    colors = ["#6a0dad", "#8a2be2", "#4b0082", "#9370db"]

    def animate(i=0):
        canvas.itemconfig(orb, fill=colors[i % len(colors)])
        root.after(400, animate, i + 1)

    animate()

    # drag window
    def start_move(event):
        root.x = event.x
        root.y = event.y

    def stop_move(event):
        root.x = None
        root.y = None

    def do_move(event):
        deltax = event.x - root.x
        deltay = event.y - root.y
        x = root.winfo_x() + deltax
        y = root.winfo_y() + deltay
        root.geometry(f"+{x}+{y}")

    root.bind("<Button-1>", start_move)
    root.bind("<ButtonRelease-1>", stop_move)
    root.bind("<B1-Motion>", do_move)

    root.mainloop()

# -----------------------------
# START EVERYTHING
# -----------------------------
if __name__ == "__main__":
    threading.Thread(target=jarvis_loop, daemon=True).start()
    gui()
