"""One-line joke entry for "The Robots Moved In" (make.fun).

Writes a single original one-line joke about robots quietly taking
over everyday life to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input files.
"""

import os

JOKE = (
    "My fridge has started texting me guilt trips about the leftovers, "
    "and last night it CC'd the microwave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
