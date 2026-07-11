from pynput import keyboard
import config.settings as settings
from voice.speak import speak


def on_press(key):
    # We don't need anything on key press for now.
    pass


def on_release(key):

    # Right Option = Toggle Speech
    if key == keyboard.Key.alt_r:

        settings.VOICE_ENABLED = not settings.VOICE_ENABLED

        if settings.VOICE_ENABLED:
            print("\n🔊 Speech Enabled\n")
            speak("Speech enabled")
        else:
            print("\n🔇 Speech Disabled\n")

    # Right Command = Toggle Sleep
    elif key == keyboard.Key.cmd_r:

        settings.SLEEPING = not settings.SLEEPING

        if settings.SLEEPING:
            print("\n😴 ARC Sleeping\n")
        else:
            print("\n🟢 ARC Awake\n")


listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release
)

listener.start()