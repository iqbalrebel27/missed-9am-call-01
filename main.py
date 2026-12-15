#!/usr/bin/env python3
"""Write the one-line excuse entry to MAKEFUN_OUTPUT_DIR/output/entry.txt."""
import os
from pathlib import Path

TEXT = (
    "I took the bins out in slippers at 8:58, the door clicked shut, "
    "and I spent the 9 AM call watching my laptop attend it through "
    "the kitchen window."
)


def main() -> None:
    assert "\n" not in TEXT, "entry must be one line"
    assert len(TEXT) <= 200, f"entry too long: {len(TEXT)} chars"
    lowered = TEXT.lower()
    assert "alarm" not in lowered and "traffic" not in lowered
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"chars={len(TEXT)}")


if __name__ == "__main__":
    main()
