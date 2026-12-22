"""Write the late-reply excuse entry to /output/entry.txt."""

import os

EXCUSE = (
    "I drafted 14 replies to your message over 6 days, each warmer than "
    "the last, then archived the thread by accident and promoted the "
    "drafts to a private memorial. This is reply 15, the cold one."
)


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(EXCUSE)


if __name__ == "__main__":
    emit()
