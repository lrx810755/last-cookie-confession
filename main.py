# The cookie confession: 119 characters, inside the 120 limit.
import os
from pathlib import Path

TEXT = (
    "At 11:47 p.m. I ate the last cookie to save Santa a trip, "
    "left him 3 carrots, and Gerald the cat signed the confession."
)


def write_entry() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
