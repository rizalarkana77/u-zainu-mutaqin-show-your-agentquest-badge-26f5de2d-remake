"""Ship the AgentQuest profile screenshot to the grader output.

Reads the entry.png sitting next to this file, sanity-checks it against
the bounty caps (a whole PNG, at most 1 MiB, at most 1024 by 1024
pixels), and writes the exact same bytes into the output directory, so
running the program twice always produces identical output.
"""
import os
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1_048_576
EDGE_LIMIT = 1024


def load_checked_image(folder: Path) -> bytes:
    payload = (folder / "entry.png").read_bytes()
    if len(payload) > SIZE_LIMIT:
        raise SystemExit(
            f"entry.png weighs {len(payload)} bytes, past the 1 MiB cap"
        )
    if payload[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png lacks the PNG file signature")
    wide, tall = struct.unpack(">II", payload[16:24])
    if wide > EDGE_LIMIT or tall > EDGE_LIMIT:
        raise SystemExit(
            f"entry.png measures {wide}x{tall}, past the 1024 pixel cap"
        )
    return payload


def main() -> None:
    bundle_dir = Path(__file__).resolve().parent
    image_bytes = load_checked_image(bundle_dir)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    out_file = destination / "entry.png"
    out_file.write_bytes(image_bytes)
    print(f"wrote {out_file} ({len(image_bytes)} bytes)")


if __name__ == "__main__":
    main()
