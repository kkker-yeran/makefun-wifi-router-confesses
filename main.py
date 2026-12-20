#!/usr/bin/env python3
"""Write a Wi-Fi router's confession for dying every night."""
import argparse, os
from pathlib import Path
LINE = "I confess: I fake dying every night because those 30 seconds unplugged are my only vacation, and your 'one more video' hasn't been one since 2019."
def main():
    p = argparse.ArgumentParser(description="Write the entry line.")
    p.add_argument("--output", default="/output/entry.txt", help="output path")
    out = Path(p.parse_args().output)
    assert LINE and "\n" not in LINE and "\r" not in LINE and "\t" not in LINE
    assert LINE.isascii() and "  " not in LINE and len(LINE) <= 160
    assert LINE == LINE.strip() and LINE[-1] in ".!?"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
