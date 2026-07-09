import subprocess


def github_status():
    result = subprocess.run(
        ["git", "status", "--short"],
        capture_output=True,
        text=True
    )

    return result.stdout.strip()


def github_push(message):

    subprocess.run(["git", "add", "."])

    subprocess.run(["git", "commit", "-m", message])

    subprocess.run(["git", "push"])

    print("✅ Changes pushed to GitHub.")