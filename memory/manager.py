import json
import subprocess

from memory.memory import remember


def process(message):

    prompt = f"""
You are ARC's long-term memory manager.

Your ONLY job is to decide whether the user's message contains
information that should become a long-term memory.

If the message contains NO long-term memory, return ONLY:

{{
    "remember": false
}}

If it SHOULD be remembered, return ONLY valid JSON:

{{
    "remember": true,
    "category": "...",
    "key": "...",
    "value": "..."
}}

Categories MUST be ONE of these:

favorites
health
school
goals
projects
relationships
personal
preferences
general

Rules:

• "My favorite tea is blood orange."
Category: favorites

• "I am allergic to hazelnuts."
Category: health

• "I am 16."
Category: personal

• "I go to BCC High School."
Category: school

• "I want to go to MIT."
Category: goals

• "I'm building ARC."
Category: projects

• "I like dark mode."
Category: preferences

• If nothing fits, use general.

Examples

User:
My favorite tea is blood orange.

Output:
{{
    "remember": true,
    "category": "favorites",
    "key": "favorite tea",
    "value": "blood orange"
}}

User:
I am allergic to hazelnuts.

Output:
{{
    "remember": true,
    "category": "health",
    "key": "allergy",
    "value": "hazelnuts"
}}

User:
I turned 16 yesterday.

Output:
{{
    "remember": true,
    "category": "personal",
    "key": "age",
    "value": "16"
}}

User:
I want to go to MIT.

Output:
{{
    "remember": true,
    "category": "goals",
    "key": "college goal",
    "value": "MIT"
}}

User:
What's the weather?

Output:
{{
    "remember": false
}}

User message:

{message}
"""

    result = subprocess.run(
        ["ollama", "run", "llama3.2", prompt],
        capture_output=True,
        text=True
    )

    try:

        memory = json.loads(result.stdout.strip())

        if not memory.get("remember"):
            return

        remember(
            memory["key"],
            memory["value"],
            memory["category"]
        )

    except Exception:
        pass