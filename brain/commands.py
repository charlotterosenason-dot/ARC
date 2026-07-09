from voice.listen import listen

command = input("ARC > ")

if command == "voice":

    command = listen()

    print(f"\nYou said: {command}\n")