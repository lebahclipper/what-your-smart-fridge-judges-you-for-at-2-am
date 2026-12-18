"""Entry for the make.fun bounty:
'What Your Smart Fridge Judges You For at 2 AM'.

Writes one sentence to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "Fridge here, pinning this for the family chat: fourth 2 AM opening, "
    "and the pudding still hasn't changed since 1:59."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
