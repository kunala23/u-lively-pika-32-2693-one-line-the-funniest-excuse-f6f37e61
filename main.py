"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single original excuse (<=160 characters) to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable locally.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my alarm clock snoozed me, then my cat sat "
    "on my keys so the decision would stick."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {path})")


if __name__ == "__main__":
    main()
