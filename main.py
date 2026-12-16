"""Write the 2 a.m. bank-account text to /output/entry.txt."""

import os
from pathlib import Path

TEXT = (
    "2:03 a.m. Hi, it's the $12.40 left in your checking account. "
    "Your $88 tactical garden gnome from Amazon ships tomorrow. "
    "He'd better guard us from you."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
