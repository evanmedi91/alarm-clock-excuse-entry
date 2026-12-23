"""Volume of Your Conscience -- writes the entry text to /output/entry.txt."""
import os

TEXT = 'I did ring - at the exact volume of your conscience, which you have been snoozing since 2019.'
LIMIT = 160


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(TEXT) <= LIMIT and TEXT.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
