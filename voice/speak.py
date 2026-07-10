import subprocess
import config.settings as settings

VOICE = "Ava"


def speak(text):

    print(f"\nARC: {text}\n")

    if settings.VOICE_ENABLED:
        subprocess.run(["say", "-v", VOICE, text])