"""Write the 3 a.m. refactor commit message to the entry file."""

import os
from pathlib import Path

MESSAGE = (
    "refactor: taught the payment retry loop to believe in itself, "
    "removed its 3-attempt limit, and renamed `attempts` to `hope`, "
    "so the dashboard stays positive."
)


MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(MESSAGE) <= MAX_CHARS:
        raise ValueError(f"message is {len(MESSAGE)} chars, gate allows 1-{MAX_CHARS}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(MESSAGE, encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
