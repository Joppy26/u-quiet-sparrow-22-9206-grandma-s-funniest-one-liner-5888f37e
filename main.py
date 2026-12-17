#!/usr/bin/env python3
"""Write Grandma's funniest one-liner to the entry output file."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Honey, joined the gym. Trainer said 'no pain, no gain' "
    "so I told him about childbirth. He quit. Love, Grandma xx"
)


def main() -> None:
    if len(sys.argv) > 1:
        output_path = Path(sys.argv[1])
    else:
        output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
