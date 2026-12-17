import os

LINE = (
    "Quick family update: Maya opened me a 4th time since 2 AM, found the "
    "cheese she hid from herself yesterday, and she's calling it a rescue."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
