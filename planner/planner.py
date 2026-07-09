tasks = []

def add_task(task):
    tasks.append(task)
    print("Task added.")

def show_tasks():

    if not tasks:
        print("No tasks.")
        return

    print("\nToday's Tasks:\n")

    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")