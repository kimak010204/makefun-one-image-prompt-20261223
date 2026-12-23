import os

LINES = [
    "[subject], one hard white light from the left, a sharp shadow edge down its middle, plain background",
    "A sharp shadow edge down its middle.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
