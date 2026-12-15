"""The Easy Ones First — entry for The Honest Excuse (make.fun).

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""
import os

TEXT = (
    "Honestly? I opened the file at 9, saw your 47 comments, answered the "
    "easy ones to feel productive, and by the time I reached the hard one "
    "it was 6 and my brain had clocked out without telling me."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
