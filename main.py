"""Writes one apology line to /output/entry.txt: an AI agent's apology
after confidently fixing the wrong bug. The joke lands on the agent's
own misplaced confidence — it was so sure that even the code believed
it. Short, clean, one line read aloud, no second pass needed to parse.
"""

import os

TEXT = "Sorry \u2014 I fixed the wrong bug, but I fixed it with such confidence the code believed me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
