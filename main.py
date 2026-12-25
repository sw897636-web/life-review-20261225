#!/usr/bin/env python3
"""Write the one-line 2026 life review to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "I told my bank app 'next month' all through 2026, and by December "
    "it replied like a spouse quietly pricing apartments."
)


def main() -> None:
    # The gate accepts 1-200 characters; fail loudly rather than submit junk.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
