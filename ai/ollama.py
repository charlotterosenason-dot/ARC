import subprocess
from pathlib import Path

# Load ARC's personality once when the program starts
PERSONALITY_FILE = Path(__file__).parent / "personality.txt"

with open(PERSONALITY_FILE, "r") as file:
    PERSONALITY = file.read()


def ask_ai(prompt):

    full_prompt = f"""
{PERSONALITY}

User:
{prompt}

ARC:
"""

    result = subprocess.run(
        ["ollama", "run", "llama3.2", full_prompt],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()