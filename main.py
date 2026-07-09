from voice.listen import listen
from app.startup import startup
from brain.router import route

startup()

print("Hello Charlotte.")
print("I'm ARC.")
print("How can I help you today?\n")

while True:

    command = input("ARC > ")

    if command.lower() == "quit":
        print("Goodbye!")
        break

    if command.lower() == "voice":

        command = listen()

        print(f"\nYou said: {command}\n")

    route(command)