"""The Fridge Texts at 3AM — one-liner entry.

Final line is 126 characters (limit: 160).
"""

from pathlib import Path

LINE = (
    "3am. third handful of shredded cheese, no plate, door still open. "
    "i'm not judging, i'm just cold and emotionally involved now."
)


def main() -> None:
    print(LINE)
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
