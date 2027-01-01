
import tkinter as tk
from tkinter import scrolledtext
import datetime
import webbrowser
import subprocess
import threading
import urllib.parse

# Optional voice libraries
try:
    import pyttsx3
    voice_engine = pyttsx3.init()
    voice_engine.setProperty("rate", 175)
    VOICE_AVAILABLE = True
except Exception:
    voice_engine = None
    VOICE_AVAILABLE = False

try:
    import speech_recognition as sr
    MIC_AVAILABLE = True
except ImportError:
    MIC_AVAILABLE = False


# -------------------------------
# RICKY AI SETTINGS
# -------------------------------

APP_NAME = "RICKY AI"

def speak(message):
    if VOICE_AVAILABLE:
        try:
            voice_engine.say(message)
            voice_engine.runAndWait()
        except Exception:
            pass


def respond(message):
    chat_box.config(state="normal")
    chat_box.insert(tk.END, "\nRICKY AI: " + message + "\n")
    chat_box.config(state="disabled")
    chat_box.see(tk.END)


# -------------------------------
# AI COMMAND SYSTEM
# -------------------------------

def process_command(command):
    command = command.lower().strip()

    if not command:
        return

    respond("You: " + command)

    if "hello" in command or "hi" in command:
        answer = "Hello! Welcome back. How can I help you?"

    elif "your name" in command:
        answer = "My name is RICKY AI. I am your personal assistant."

    elif "time" in command:
        answer = "The time is " + datetime.datetime.now().strftime("%I:%M %p")

    elif "date" in command:
        answer = "Today is " + datetime.datetime.now().strftime("%d %B %Y")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        answer = "Opening Google."

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        answer = "Opening YouTube."

    elif "open instagram" in command:
        webbrowser.open("https://www.instagram.com")
        answer = "Opening Instagram."

    elif "open notepad" in command:
        subprocess.Popen(["notepad.exe"])
        answer = "Opening Notepad."

    elif "open calculator" in command:
        subprocess.Popen(["calc.exe"])
        answer = "Opening Calculator."

    elif command.startswith("search "):
        query = command[7:].strip()
        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
        webbrowser.open(url)
        answer = "Searching Google for " + query

    elif "who created you" in command:
        answer = "I was created using Python for Ricky."

    elif "help" in command:
        answer = (
            "You can ask me to: "
            "tell time, tell date, open Google, "
            "open YouTube, open Instagram, "
            "open Notepad, open Calculator, "
            "or search something on Google."
        )

    elif "exit" in command or "goodbye" in command:
        answer = "Goodbye! Have a great day."

    else:
        answer = (
            "I don't know that answer yet. "
            "Try typing help to see my commands."
        )

    respond(answer)

    # Speak without blocking the chat interface
    if VOICE_AVAILABLE:
        threading.Thread(
            target=speak,
            args=(answer,),
            daemon=True
        ).start()


# -------------------------------
# SEND MESSAGE
# -------------------------------

def send_message():
    command = message_entry.get().strip()

    if command:
        message_entry.delete(0, tk.END)
        process_command(command)


# -------------------------------
# MICROPHONE
# -------------------------------

def listen_voice():
    if not MIC_AVAILABLE:
        respond("Microphone support is not installed.")
        return

    def listen():
        try:
            recognizer = sr.Recognizer()

            with sr.Microphone() as source:
                root.after(
                    0, lambda: respond("Listening... Speak now!")
                )
                recognizer.adjust_for_ambient_noise(
                    source, duration=0.5
                )
                audio = recognizer.listen(
                    source, timeout=5, phrase_time_limit=8
                )

            text = recognizer.recognize_google(audio)

            root.after(
                0, lambda: process_command(text)
            )

        except Exception:
            root.after(
                0, lambda: respond(
                    "Could not hear you. Please try again."
                )
            )

    threading.Thread(target=listen, daemon=True).start()


# -------------------------------
# CLEAR CHAT
# -------------------------------

def clear_chat():
    chat_box.config(state="normal")
    chat_box.delete("1.0", tk.END)
    chat_box.insert(tk.END, "RICKY AI: Chat cleared. Hello Ricky!\n")
    chat_box.config(state="disabled")


# -------------------------------
# GRAPHICAL INTERFACE
# -------------------------------

root = tk.Tk()
root.title("RICKY AI - Personal Assistant")
root.geometry("750x600")
root.minsize(500, 450)
root.configure(bg="#101820")

# Heading
heading = tk.Label(
    root,
    text="RICKY AI",
    font=("Arial", 26, "bold"),
    fg="#00D9FF",
    bg="#101820"
)
heading.pack(pady=(15, 3))

subtitle = tk.Label(
    root,
    text="YOUR PERSONAL PYTHON ASSISTANT",
    font=("Arial", 10),
    fg="white",
    bg="#101820"
)
subtitle.pack(pady=(0, 12))

# Chat area
chat_box = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 11),
    bg="#192734",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=12,
    pady=12
)
chat_box.pack(
    fill=tk.BOTH,
    expand=True,
    padx=18,
    pady=10
)

chat_box.insert(
    tk.END,
    "RICKY AI: Hello Ricky! I am ready to help you.\n"
)
chat_box.config(state="disabled")

# Input area
bottom = tk.Frame(root, bg="#101820")
bottom.pack(fill=tk.X, padx=18, pady=12)

message_entry = tk.Entry(
    bottom,
    font=("Arial", 12),
    bg="#253746",
    fg="white",
    insertbackground="white",
    relief="flat"
)
message_entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    ipady=12,
    padx=(0, 8)
)

send_button = tk.Button(
    bottom,
    text="SEND",
    command=send_message,
    bg="#007BFF",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15
)
send_button.pack(side=tk.LEFT, padx=3)

mic_button = tk.Button(
    bottom,
    text="MIC",
    command=listen_voice,
    bg="#00A878",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15
)
mic_button.pack(side=tk.LEFT, padx=3)

clear_button = tk.Button(
    root,
    text="CLEAR CHAT",
    command=clear_chat,
    bg="#374957",
    fg="white",
    relief="flat",
    padx=15,
    pady=7
)
clear_button.pack(pady=(0, 12))

message_entry.bind("<Return>", lambda event: send_message())

root.mainloop()
