"""Funniest One-Line Review of Your Own Life in 2026, for make.fun."""

import os

LINE = (
    "Four stars: 2026 had great characters, terrible pacing, and a "
    "plot twist every Tuesday - I cried in act two, but I'm renewing "
    "for another season."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
