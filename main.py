"""Write the one-sentence Wi-Fi backup plan to /output/entry.txt."""

import os

ENTRY = (
    "When the Wi-Fi dies, I make toast, because the toaster is now our "
    "fastest device: it pops up in two minutes and never asks me to "
    "accept cookies."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = ENTRY.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
