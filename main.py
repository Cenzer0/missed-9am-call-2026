# SPDX-License-Identifier: MIT
"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = "Sorry — my toddler hid my phone in the laundry basket at 8:58, then demanded a banana ransom for its location."


def main() -> None:
    # Revision: honour MAKEFUN_OUTPUT_DIR / OUTPUT_DIR for local runs.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
