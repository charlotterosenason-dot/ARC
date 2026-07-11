from app.startup import startup

from brain.router import route

from voice.listen import listen
from voice import pushtotalk

import voice.hotkeys

import threading
import time
import config.settings as settings



# ----------------------------
# Voice Thread
# ----------------------------

def voice_loop():

    while True:

        if not settings.SLEEPING and pushtotalk.listening:

            command = listen()

            if command:

                print(f"\nYou said: {command}\n")

                route(command)

            # Wait until Option is released
            while pushtotalk.listening:
                time.sleep(0.05)

        time.sleep(0.05)


# ----------------------------
# Start ARC
# ----------------------------

startup()

threading.Thread(
    target=voice_loop,
    daemon=True
).start()


# ----------------------------
# Main Loop (Keyboard)
# ----------------------------

while True:

    try:

        command = input("ARC > ").strip()

        if settings.SLEEPING and command.lower() not in ["wake", "quit"]:

            print("😴 ARC is sleeping. Type 'wake'.")

            continue

        if not command:
            continue

        if command.lower() == "quit":
            print("Goodbye!")
            break

        if command.lower() == "voice":
            command = listen()
            if command:
                print(f"\nYou said: {command}\n")

        route(command)

    except KeyboardInterrupt:

        print("\nGoodbye!")
        break