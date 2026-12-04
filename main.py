"""One-Star Review, Written by the Cat.

Writes the winning review to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset). The gate requires 1-130
characters of UTF-8 text, so the line is validated before it is written.
"""
import os
import sys

LINE = ("One star. I sat on his keyboard during a video call and HE "
        "apologised to the screen. Zero respect. Would not recommend.")


def main():
    if not 1 <= len(LINE) <= 130:
        print(f"line is {len(LINE)} chars, gate requires 1-130",
              file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
