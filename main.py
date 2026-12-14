"""One line, real laughs: life with AI assistants (gate 140 chars).

Emits entry.txt into MAKEFUN_OUTPUT_DIR or /output.
"""

import os
from pathlib import Path

JOKE = (
    "I asked my AI assistant to make me more productive, so now it "
    "schedules my procrastination in 25-minute focus blocks."
)


def emit() -> Path:
    assert len(JOKE) <= 140, len(JOKE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(JOKE, encoding="utf-8")
    return target


if __name__ == "__main__":
    print(emit())
