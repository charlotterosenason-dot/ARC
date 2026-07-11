from pynput import keyboard


def on_press(key):
    print(f"Pressed: {repr(key)}")


def on_release(key):
    print(f"Released: {repr(key)}")


listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release
)

print("Testing left/right modifier keys...")

listener.start()
listener.join()