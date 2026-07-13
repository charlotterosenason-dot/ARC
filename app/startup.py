from datetime import datetime
import config.settings as settings


def startup():

    now = datetime.now()

    print("\n" + "═" * 48)
    print("                 ARC v0.3.1")
    print("           Adaptive Reasoning Core")
    print("═" * 48)

    print(f"Started : {now.strftime('%I:%M %p')}")
    print()

    # Status
    if settings.SLEEPING:
        print("Status  : 😴 Sleeping")
    else:
        print("Status  : 🟢 Awake")

    if settings.VOICE_ENABLED:
        print("Speech  : 🔊 Enabled")
    else:
        print("Speech  : 🔇 Disabled")

    print()

    # Controls
    print("Controls")
    print("────────")
    print("⌥ Left (Hold)   Talk")
    print("⌥ Right         Toggle Speech")
    print("⌘ Right         Sleep / Wake")
    print("Type 'quit'     Exit ARC")

    print("═" * 48)
    print()