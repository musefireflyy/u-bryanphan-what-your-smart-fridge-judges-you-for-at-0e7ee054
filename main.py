"""What Your Smart Fridge Judges You For at 2 AM — one-line entry."""

import os

LINE = (
    "Fourth opening tonight, 2 AM: the leftovers still haven't "
    "changed, so I'm charging rent for the cold glow you're using "
    "as a nightlight."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
