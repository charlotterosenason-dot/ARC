from voice.speak import speak
from ai.ollama import ask_ai 
from memory.memory import remember, show_memory
from planner.planner import add_task, show_tasks
from integrations.mac import open_app
from integrations.github import github_status, github_push 
import config.settings as settings
from memory.manager import process
from memory.memory import (
    remember,
    show_memory,
    forget,
    search_memory,
    show_category
)


def route(command):

    if command.startswith("remember"):

        text = command.replace("remember", "").strip()

        if "=" in text:

            key, value = text.split("=", 1)

            remember(key.strip(), value.strip())

        else:

            print("Use: remember favorite color = blue")

    # ----------------------------
    # Memory Commands
    # ----------------------------

    elif command == "memory":

        show_memory()

    elif command.startswith("memory "):

        category = command.replace("memory", "").strip().lower()

        show_category(category)

    elif command.startswith("forget"):

        key = command.replace("forget", "").strip()

        forget(key)

    elif command.startswith("search memory"):

        search = command.replace("search memory", "").strip()

        search_memory(search)

    elif command == "what do you know about me":

        show_memory()

    elif command == "tasks":
        show_tasks()

    elif command.startswith("task"):

        task = command.replace("task", "").strip()

        add_task(task)

    elif command.startswith("open"):

        app = command.replace("open", "").strip()

        open_app(app)

    elif command == "help":

        print("""
Commands

remember favorite color = blue

memory

task Finish chemistry

tasks

open Safari

quit
""")

    elif command == "github":

        changes = github_status()

        if not changes:
            print("No changes to commit.")
        else:
            print("\nChanged files:\n")
            print(changes)

            message = input("\nCommit message: ")

            github_push(message)
    elif command == "voice on":

        settings.VOICE_ENABLED = True

        print("🔊 Voice enabled.")

    elif command == "voice off":

        settings.VOICE_ENABLED = False

        print("🔇 Voice disabled.")
    elif command == "sleep":
        settings.SLEEPING = True
        print("😴 ARC is now sleeping.")

    elif command == "wake":
        settings.SLEEPING = False
        print("✅ ARC is awake.")

    elif command.startswith("forget"):
        key = command.replace("forget", "").strip()
        forget(key)

    else:
        if settings.SLEEPING:
            print("😴 ARC is sleeping. Type 'wake' first.")
            return

        print("\nARC is thinking...\n")
        process(command)
        answer = ask_ai(command)
        speak(answer)