"""Copy the AgentQuest profile screenshot to the output directory.

The entry is one 1024x1024 PNG profile screenshot showing the badge
held, the check-in streak, the wallet address, and one line about the
first check-in.
"""
import os
import sys

MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        sys.exit("entry.png exceeds 1 MiB")
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        sys.exit("entry.png is not a PNG")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        sys.exit(f"entry.png is {width}x{height}, over the 1024 limit")

    with open(dst, "wb") as fh:
        fh.write(data)
    print(f"wrote {dst} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
