"""Contest entry for "Best One-Line Roast of AI Agents Wins" (upgrade).

One sentence, at most 160 characters, roasting overhyped AI agents.
The upgrade drops the scheduling gag of the first version and aims at
the autonomy hype itself: a flawless demo that still needs a human to
get past the CAPTCHA standing guard over the robot uprising.
The joke needs no second line: the gatekeeper of the automation age
turns out to be a checkbox that says "I am not a robot".
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Your 'autonomous' agent demo ran flawlessly for nine minutes, then stopped to ask a human to solve the CAPTCHA between it and replacing all humans."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
