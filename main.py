from app.startup import startup
from brain.router import route

startup()

while True:

    command = input("ARC > ")

    if command.lower() == "quit":
        print("Goodbye!")
        break

    route(command)
    