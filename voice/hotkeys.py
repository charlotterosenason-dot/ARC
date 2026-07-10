from pynput import keyboard
import config.settings as settings
from voice.speak import speak


def on_press(key):

    try:
        # Temporary: press J to toggle speech
        if key.char.lower() == "j":

            settings.VOICE_ENABLED = not settings.VOICE_ENABLED

            if settings.VOICE_ENABLED:
                print("\n🔊 Speech Enabled\n")
                speak("Speech Enabled")
            
            else:
                print("\n🔇 Speech Disabled\n")

    except AttributeError:
        pass


listener = keyboard.Listener(
    on_press=on_press
)

listener.start()