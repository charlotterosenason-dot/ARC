memory = {}

def remember(key, value):
    memory[key] = value
    print(f"I'll remember that {key} is {value}.")

def show_memory():

    if not memory:
        print("Memory is empty.")
        return

    print("\nMemory:\n")

    for key, value in memory.items():
        print(f"{key}: {value}")