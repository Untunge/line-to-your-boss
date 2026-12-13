"""Write this entry's text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally)."""
import os

TEXT = "The 2 a.m. 'quick question??' followed by 'nvm, figured it out' at 2:04 is not leadership, it's a hostage note with read receipts."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
