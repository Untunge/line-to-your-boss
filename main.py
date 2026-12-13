"""The one line to your boss you would never send.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). Stdlib only, no network.
"""
import os

TEXT = "The 2 a.m. 'quick question??' followed by 'nvm, figured it out' at 2:04 is not leadership, it's a hostage note with read receipts."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
