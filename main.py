"""Write the one-line cat-on-shoes excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my cat claimed my warm shoes as a heated throne, "
    "refuses to move, and slow-blinked at my 9 a.m. meeting like it was a suggestion."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
