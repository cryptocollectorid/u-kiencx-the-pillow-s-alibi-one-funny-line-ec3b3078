"""The Pillow's Alibi: one funny line."""
import os
from pathlib import Path

ENTRY = (
    "In my defence, I was merely holding your head hostage until it "
    "confessed why it sets five alarms and trusts none of them."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
