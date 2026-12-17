"""Explain a modern job to grandma in one sentence."""

import os

LINE = (
    "Grandma, I'm an influencer: companies pay me to smile on camera, "
    "hold their soup, and pretend it's my recipe."
)


def main() -> None:
    # Gate: one sentence, at most 25 words and 200 characters.
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
