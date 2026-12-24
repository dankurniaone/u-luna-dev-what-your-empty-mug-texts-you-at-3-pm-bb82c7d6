"""Empty mug, 3 pm: prints the entry and writes entry.txt where it can.

Outputs are guarded so a missing or unwritable directory never
stops the line itself from printing.
"""

import os

LINE = "i'm not mad. just your empty mug who saw you refill your water bottle twice since 2:30. twice. it's 3. my turn. refill me or don't. (do.)"


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except OSError:
            continue


def main():
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
