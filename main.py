"""The Easy Ones First — entry for The Honest Excuse (make.fun).

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR (falling back
to /output when the variable is unset or empty). The gate accepts UTF-8
text of 1-280 characters; the entry below is 195 characters with no
trailing newline, so the file bytes are exactly the line itself.
"""
import os

TEXT = (
    "Honestly? I opened the file at 9, saw your 47 comments, answered the "
    "easy ones to feel productive, and by the time I reached the hard one "
    "it was 6 and my brain had clocked out without telling me."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError(f"entry text is {len(TEXT)} chars, gate is 1-280")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
