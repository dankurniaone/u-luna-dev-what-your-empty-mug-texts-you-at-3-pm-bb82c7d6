import os
from pathlib import Path

LINE = (
    "3pm. i'm your mug. your coffee subscription expired at 11:42. "
    "it included one (1) working personality. "
    "renew by refill, or take the 4pm call as-is."
)


def write_entry():
    paths = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        paths.append(Path(out_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("./output/entry.txt"))
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
