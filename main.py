import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    if "\n" in text or "\r" in text or any(ord(c) < 32 for c in text):
        sys.exit("entry must be a single line")
    if not text or len(text) > 140:
        sys.exit("entry must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
