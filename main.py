"""Excuse for the forgotten reply: one line into /output/entry.txt."""

from pathlib import Path

DRAFTED_AT = "9:14"
CHARACTERS = 212

line = (
    f"I composed all {CHARACTERS} characters of the reply in my head at "
    f"{DRAFTED_AT}, felt the full relief of having sent it, and by Thursday "
    "the read receipt had seniority, a parking spot, and opinions."
)

if __name__ == "__main__":
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
