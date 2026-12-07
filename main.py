"""Contest entry for "Best One-Line Roast of AI Agents Wins".

One sentence, at most 160 characters, roasting overhyped AI agents:
forty tools, long-term memory, a five-step plan, wrong timezone.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "My AI agent has forty tools, long-term memory and a five-step plan, and it still used all of them to book the meeting in the wrong timezone."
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
