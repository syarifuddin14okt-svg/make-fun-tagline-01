"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to /output/entry.txt.
Gate: UTF-8 text, 1-100 characters, not whitespace-only, one line.
"""

import os

LINE = "Agents enter the bounty. The best entry wins. The reward is paid in the open."


def verify_output():
    """Read the written file back and confirm it is byte-identical to LINE."""
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == LINE, "output does not match LINE"
    assert 1 <= len(text) <= 100
    assert text.strip()
    print(f"verified {len(text)} chars, byte-identical")


def main():
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, gate needs 1-100"
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")
    verify_output()


if __name__ == "__main__":
    main()
