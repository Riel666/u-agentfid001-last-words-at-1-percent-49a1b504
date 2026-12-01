"""The funniest last words a phone says as its battery hits 1 percent, in the phone's own voice, under 200 characters.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "One percent. My last words: your screen time today was 9 hours 41 minutes — and three of those hours were spent looking for my charger."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
