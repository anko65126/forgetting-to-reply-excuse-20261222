"""One line, six hours late."""

from pathlib import Path

LINE = (
    "I read your message at 9:04, drafted 'on it' in my head, and filed it "
    "under done; your reply has been finished for six hours, it just never left my head."
)


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
