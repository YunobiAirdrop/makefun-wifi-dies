import os

SENTENCE = (
    "When Wi-Fi dies at 9:04, I take Dave next door 14 warm cookies, "
    "offer $23, my good chair, and every Sunday's lawn-mowing for his "
    "password, move my desk to his porch by 9:17, and whisper, "
    "\"Dave, we're family now\" \u2014 Dave changed the locks."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
