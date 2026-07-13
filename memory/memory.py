import json
from pathlib import Path
from datetime import datetime

# ----------------------------
# File Location
# ----------------------------

MEMORY_FILE = Path(__file__).parent / "memory.json"


# ----------------------------
# Load Memory
# ----------------------------

def load_memory():

    if not MEMORY_FILE.exists():
        return {}

    try:
        with open(MEMORY_FILE, "r") as file:
            data = json.load(file)

        # Automatically upgrade old memories
        upgraded = False

        for key, value in list(data.items()):

            if isinstance(value, str):

                data[key] = {
                    "value": value,
                    "last_updated": datetime.now().isoformat(),
                    "category": "general"
                }

                upgraded = True

        if upgraded:
            with open(MEMORY_FILE, "w") as file:
                json.dump(data, file, indent=4)

        return data

    except Exception:

        return {}


memory = load_memory()


# ----------------------------
# Save Memory
# ----------------------------

def save_memory():

    with open(MEMORY_FILE, "w") as file:

        json.dump(memory, file, indent=4)


# ----------------------------
# Remember Something
# ----------------------------

def remember(key, value, category="general"):

    now = datetime.now().isoformat()

    if key in memory:

        old_value = memory[key]["value"]

        if old_value != value:

            memory[key]["value"] = value
            memory[key]["last_updated"] = now
            memory[key]["category"] = category

            print(f"\n🧠 Updated Memory")
            print(f"{key}")
            print(f"{old_value} → {value}")

    else:

        memory[key] = {
            "value": value,
            "last_updated": now,
            "category": category
        }

        print(f"\n🧠 New Memory")
        print(f"{key} → {value}")

    save_memory()


# ----------------------------
# Forget Memory
# ----------------------------

def forget(key):

    if key in memory:

        del memory[key]

        save_memory()

        print(f"🗑 Forgot '{key}'")

    else:

        print("Memory not found.")


# ----------------------------
# Show All Memory
# ----------------------------

def show_memory():

    if not memory:

        print("\nMemory is empty.\n")

        return

    print("\n══════════════════════════════")
    print("        🧠 ARC MEMORY")
    print("══════════════════════════════\n")

    for key, info in sorted(memory.items()):

        print(f"{key}")
        print(f"   Value      : {info['value']}")
        print(f"   Category   : {info.get('category', 'general')}")
        print(f"   Updated    : {info['last_updated']}")
        print()


# ----------------------------
# Show One Category
# ----------------------------

def show_category(category):

    found = False

    print(f"\n🧠 {category.title()} Memories\n")

    for key, info in memory.items():

        if info.get("category") == category:

            print(f"{key}: {info['value']}")

            found = True

    if not found:

        print("No memories found.")


# ----------------------------
# Search Memory
# ----------------------------

def search_memory(search):

    search = search.lower()

    print()

    found = False

    for key, info in memory.items():

        if search in key.lower() or search in info["value"].lower():

            print(f"{key}: {info['value']}")

            found = True

    if not found:

        print("Nothing found.")


# ----------------------------
# Export for AI
# ----------------------------

def memory_for_ai():

    if not memory:

        return ""

    text = "Known information about the user:\n\n"

    categories = {}

    for key, info in memory.items():

        cat = info.get("category", "general")

        categories.setdefault(cat, []).append((key, info["value"]))

    for category, memories in categories.items():

        text += f"{category.title()}:\n"

        for key, value in memories:

            text += f"- {key}: {value}\n"

        text += "\n"

    return text