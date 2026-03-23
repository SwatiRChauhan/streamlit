import pyttsx3
import time
import threading
from config import VOICE_DELAY

engine = pyttsx3.init()
engine.setProperty('rate', 150)

last_msg = ""
last_time = 0
is_speaking = False   # NEW: prevents overlapping speech


def speak(msg):
    global last_msg, last_time, is_speaking

    now = time.time()

    # Avoid repeating same message too quickly
    if msg == last_msg and now - last_time < VOICE_DELAY:
        return

    # Prevent overlapping speech
    if is_speaking:
        return

    last_msg = msg
    last_time = now

    def run():
        global is_speaking
        is_speaking = True
        engine.say(msg)
        engine.runAndWait()
        is_speaking = False

    # Run speech in separate thread
    threading.Thread(target=run).start()