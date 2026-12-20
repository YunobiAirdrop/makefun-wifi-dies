"""Wi-Fi Dies, One Sentence: write the backup-plan sentence to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "When Wi-Fi dies at 9:04, I take Dave next door 14 warm cookies, "
    "offer $23, my good chair, and every Sunday's lawn-mowing for his "
    "password, move my desk to his porch by 9:17, and whisper, "
    "\"Dave, we're family now\" — Dave changed the locks."
)


OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
