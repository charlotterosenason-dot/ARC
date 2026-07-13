import subprocess
from pathlib import Path

from ai.history import add, get
from memory.memory import memory_for_ai

# Load ARC's personality
PERSONALITY_FILE = Path(__file__).parent / "personality.txt"

with open(PERSONALITY_FILE, "r") as file:
    PERSONALITY = file.read()


def ask_ai(prompt):

    # Save the user's message
    add("User", prompt)

    # Build memory section
    memory_text = memory_for_ai()

    # Build the full prompt
    full_prompt = f"""
{PERSONALITY}

{memory_text}

Conversation so far:

{get()}

ARC:
"""

    result = subprocess.run(
        ["ollama", "run", "llama3.2", full_prompt],
        capture_output=True,
        text=True
    )

    answer = result.stdout.strip()

    # Save ARC's response
    add("ARC", answer)

    return answer