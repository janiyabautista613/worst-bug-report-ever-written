"""The Worst Bug Report Ever Written.

Writes a single-sentence bug report (at most 160 characters) to
``entry.txt`` in the output directory preferred by the grader.
"""

import os

LINE = "The app only crashes during the client demo, the logs are empty, the screenshot is a blurry photo of a monitor, and it worked fine on my machine."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
