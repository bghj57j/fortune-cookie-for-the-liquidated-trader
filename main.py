# Fortune Cookie for the Liquidated Trader — make.fun entry.
# A single fortune cookie message for a crypto trader who has just been liquidated.
"""Fortune Cookie for the Liquidated Trader — make.fun entry.

Writes the entry line to the output directory.
"""
import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = "A stranger will enter your life and ask why you bought the top. That stranger is your future self."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
