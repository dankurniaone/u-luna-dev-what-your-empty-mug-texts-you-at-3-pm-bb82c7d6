import os

LINE = "3pm. you've lifted me empty 3 times since 2:30. optimism isn't coffee. refill me before lift four."


def main():
    destinations = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destinations.append(os.path.join(output_dir, "entry.txt"))
    destinations.append("/output/entry.txt")
    destinations.append(os.path.join(".", "output", "entry.txt"))

    for path in destinations:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE)
        except Exception:
            pass


if __name__ == "__main__":
    main()
