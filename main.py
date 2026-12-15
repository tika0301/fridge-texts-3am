"""The Fridge Texts at 3AM — one-liner entry.

Final line is 137 characters (limit: 160).
"""

from pathlib import Path

LINE = (
    "hey. it's 3am and you're eating shredded cheese straight from the bag "
    "again. i won't tell the stove, but blink twice if you need a plate."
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
