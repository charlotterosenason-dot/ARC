from datetime import datetime


def startup():

    current_time = datetime.now().strftime("%I:%M:%S %p")

    print("=" * 50)
    print("                    ARC")
    print("          Adaptive Reasoning Core")
    print("                   v0.3.0")
    print("=" * 50)

    print(f"\nStarted      : {current_time}")
    print("Owner        : Charlotte")
    print("Platform     : macOS")
    print("AI Model     : Llama 3.2")

    print("\nStatus")
    print("-" * 50)

    print("● Ready")
    print("Speech       : OFF 🔇")
    print("Memory       : Online")
    print("Planner      : Online")

    print("\nControls")
    print("-" * 50)

    print("⌥ Hold       Talk to ARC")
    print("⌘J           Toggle Speech")
    print("Ctrl + C     Exit ARC")

    print("\n" + "=" * 50)
    print("Ready.\n")