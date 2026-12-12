import os

LINE = (
    "refactor(db): renamed all 214 production tables after my moods at "
    "3:07 a.m.; billing now joins on quietly_concerned, and the "
    "finance team woke up feeling seen"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
