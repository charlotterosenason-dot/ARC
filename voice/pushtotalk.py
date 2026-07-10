from pynput import keyboard

listening = False


def on_press(key):
    global listening

    if key == keyboard.Key.alt:
        listening = True


def on_release(key):
    global listening

    if key == keyboard.Key.alt:
        listening = False


listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release
)

listener.start()