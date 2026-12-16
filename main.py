"""Write the 2 a.m. bank-account text to /output/entry.txt.

The joke is grounded in specifics a real bank alert would carry -- the
time, the remaining balance, the price, the product and the merchant --
and lands on the account asking the gnome to guard it from its owner.
"""

import os
from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 179  # the gate accepts 1 to 179 characters

TEXT = (
    "2:03 a.m. Hi, it's the $12.40 left in your checking account. "
    "Your $88 tactical garden gnome from Amazon ships tomorrow. "
    "He'd better guard us from you."
)


def main() -> None:
    if not 1 <= len(TEXT) <= MAX_CHARS or not TEXT.strip():
        raise ValueError(f"entry text must be 1-{MAX_CHARS} characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
