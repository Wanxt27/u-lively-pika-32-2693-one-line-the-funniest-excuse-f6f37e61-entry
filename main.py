"""Late, But Forgiven.

Writes a single fixed line to /output/entry.txt: the funniest excuse
for being late to work, phrased as a store listing for the app that
delivers it. The text never changes, so every run is byte-identical.
"""

import os

LINE = (
    "ExcuseMe! turns 'my toddler hid my keys in the cat's litter box' "
    "into a boss-ready apology in one tap: download now, arrive late "
    "but forgiven."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def validate(line):
    """Check the gate rules before a single byte is written."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must stay on one line")
    if line != line.strip():
        raise ValueError("line must not carry stray whitespace")
    if "  " in line:
        raise ValueError("line must use single spaces")
    line.encode("utf-8")  # raises when the text is not encodable


def write_atomically(path, text):
    """Stage beside the target, then swap in, so no partial file shows."""
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(staging, path)


def main():
    validate(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    write_atomically(OUT_FILE, LINE + "\n")
    with open(OUT_FILE, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise RuntimeError("entry.txt does not hold the line after writing")


if __name__ == "__main__":
    main()
