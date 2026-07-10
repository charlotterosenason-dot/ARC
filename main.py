from app.startup import startup

from brain.router import route

from voice.listen import listen
from voice import pushtotalk

import voice.hotkeys

import threading
import time


# ----------------------------
# Voice Thread
# ----------------------------

def voice_loop():

    while True:

        if pushtotalk.listening:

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