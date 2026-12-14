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
# One-liner sanity: no embedded newline, no stray padding, and the
# joke's arithmetic must still add up if the text is ever tweaked.
assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
assert "97%" in ENTRY and "3%" in ENTRY, "confidence split went missing"


def main() -> None:
    errors: list[str] = []
    for target in (Path("/output/entry.txt"), Path("./output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            # Read back so a truncated/partial write falls through to
            # the next target instead of silently passing the gate.
            if target.read_text(encoding="utf-8") != ENTRY + "\n":
                errors.append(f"{target}: read-back mismatch")
                continue
            return
        except OSError as exc:
            errors.append(f"{target}: {exc}")
            continue
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()
