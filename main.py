# All rights reserved Shell Lab 2025
# Do not modify the code, etc.
#       -- 

import pyttsx3
import time
import winsound
import webbrowser
import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO
import threading
import tempfile
import os
import subprocess


def play_music():
    try:
        music_url = "https://upload.wikimedia.org/wikipedia/commons/3/30/La_Marseillaise.ogg"
        temp_path = os.path.join(tempfile.gettempdir(), "music-shellab-marseillaise.ogg")

        if not os.path.exists(temp_path):
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(music_url, headers=headers)
            response.raise_for_status()

            with open(temp_path, "wb") as f:
                f.write(response.content)

        vlc_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
        if os.path.exists(vlc_path):
            subprocess.Popen(
                [vlc_path, "--intf", "dummy", "--play-and-exit", temp_path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
        else:
            os.startfile(temp_path)

    except Exception as e:
        print("Music error:", e)


QR_URL = "https://i.imgur.com/7Fyi4TC.png"
TEXT_MESSAGE = "FREE THE INTERNET !!!!"
URL = "https://github.com/shelllab/FREE-THE-INTERNET/tree/main"
VOICE_NAMES = ["Zira", "David", "Mark", "English"]
ALERT_MESSAGE = (
    "Critical alert! Your computer is seriously non-infected! "
    "Alert, please subscribe to the GitHub from the QR code or else! "
    "Please drop some stars on my GitHub repositories! "
) * 2

engine = pyttsx3.init()
voices = engine.getProperty('voices')
for voice in voices:
    if any(name in voice.name for name in VOICE_NAMES):
        engine.setProperty('voice', voice.id)
        break
engine.setProperty('rate', 200)
engine.setProperty('volume', 5.0)


def beep_alarm(duration=2, freq=1000, beep_length=300):
    end_time = time.time() + duration
    while time.time() < end_time:
        winsound.Beep(freq, beep_length)
        time.sleep(0.1)


def open_browser():
    webbrowser.open(URL, new=2)


def speak_message():
    for _ in range(3):
        engine.say(ALERT_MESSAGE)
        engine.runAndWait()


def get_qr_image(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        img_data = response.content
        image = Image.open(BytesIO(img_data)).resize((200, 200))
        return ImageTk.PhotoImage(image)
    except Exception as e:
        print("QR code error:", e)
        return None


def create_gui():
    root = tk.Tk()
    root.title("")
    root.geometry("550x300")

    frame = tk.Frame(root)
    frame.pack(pady=20, padx=20)

    photo = get_qr_image(QR_URL)
    if photo:
        label_img = tk.Label(frame, image=photo)
        label_img.grid(row=0, column=0, padx=20)
    else:
        tk.Label(frame, text="QR code unavailable").grid(row=0, column=0, padx=20)

    label_text = tk.Label(
        frame,
        text=TEXT_MESSAGE,
        font=("Arial", 14),
        wraplength=250,
        justify="left",
        fg="#333333"
    )
    label_text.grid(row=0, column=1, padx=20)

    root.mainloop()


if __name__ == "__main__":
    threading.Thread(target=beep_alarm, daemon=True).start()
    threading.Thread(target=play_music, daemon=True).start()
    threading.Thread(target=open_browser, daemon=True).start()
    threading.Thread(target=speak_message, daemon=True).start()

    create_gui()
