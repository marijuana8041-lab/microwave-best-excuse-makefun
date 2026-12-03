"""make.fun entry: The Microwave's Best Excuse.

Writes a single line of text (at most 280 characters) to
/output/entry.txt. Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "Look, I spun the plate for two minutes straight — that's my whole job, and I did it flawlessly. The heating part was never in my contract; talk to the magnetron, I'm just the DJ here."

MAX_CHARS = 280


def main() -> None:
    line = ENTRY
    assert line and line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
