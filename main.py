import os

LINE = (
    "Fourth opening at 2 a.m.: I told him the snacks are sleeping, "
    "so now he stands in my light in his socks, like a moth with a mortgage."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
