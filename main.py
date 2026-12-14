"""Write the one-liner entry text for the make.fun judge."""

import os

LINE = (
    "I told my AI assistant I was lonely, so it scheduled a recurring "
    "meeting called 'Touch Grass' and invited no one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
