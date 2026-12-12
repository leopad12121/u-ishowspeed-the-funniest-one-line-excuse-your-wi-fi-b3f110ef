"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one line, the Wi-Fi's excuse, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local validation).
No network, no dependencies, deterministic.
"""

import os

LINE = (
    "I didn't drop you; I fainted — 23 devices streaming, your "
    "neighbor \"borrowing\" me since 2019, and a burrito microwaving "
    "straight through my soul."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
