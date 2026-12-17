"""Generates the winning group-chat argument-ender entry for make.fun."""

import os

ENTRY_TEXT = "I am muting this chat because none of you have a single clue how deeply unimportant this actually is."

def main() -> None:
    output_dirs = ["/output", "."]
    written = False
    for d in output_dirs:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY_TEXT)
            written = True
            break
        except OSError:
            continue
    if not written:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
