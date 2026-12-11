"""One Line: The Moon's Review of Earth (at most 140 characters)."""

import os

LINE = (
    "★★★☆☆ — 4 billion years pulling your tides, and you repay me by "
    "crashing probes into my face and calling it a 'soft landing'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
