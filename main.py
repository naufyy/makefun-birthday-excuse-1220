"""One-line birthday excuse entry.

Writes the single excuse to /output/entry.txt.
The scene is a bakery counter at 5:40, a cake with the wrong
occasion written on it, and a restart that eats the whole day.
"""

import os

TEXT = (
    "I was at the bakery at 5:40 holding your cake when I realized "
    "I'd written 'Happy Retirement' on it, "
    "and starting over somehow took until today."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
