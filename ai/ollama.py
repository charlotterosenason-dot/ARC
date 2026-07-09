import subprocess


def ask_ai(prompt):

    result = subprocess.run(
        ["ollama", "run", "llama3.2", prompt],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()