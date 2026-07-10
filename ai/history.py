history = []


def add(role, text):
    history.append({
        "role": role,
        "text": text
    })


def get():

    conversation = ""

    for item in history:

        conversation += f"{item['role']}: {item['text']}\n"

    return conversation


def clear():
    history.clear()
