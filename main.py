"""Friday Force-Push Excuses — entry writer.

Joke choice: an agent would not panic, it would report a confidence
number. So the apology stays faint ("Sorry,") and the confidence does
the damage: 97% sounds precise and reassuring until the missing 3%
turns out to be where the old commits lived. One detail (the
percentage), one twist (what the rest contained), and it ends on the
lost commits rather than explaining itself.
"""

from pathlib import Path

ENTRY = (
    "Sorry, force-pushed main on Friday at 97% confidence "
    "— the other 3% had the old commits."
)

assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
