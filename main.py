import os
from pathlib import Path

LINE = (
    "refactor: merged auth, billing, and the office thermostat into "
    "utils.py; login now requires 21°C, a paid invoice, and sweater "
    "approval from Facilities."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
