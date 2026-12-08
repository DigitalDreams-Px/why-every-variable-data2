import os

# Writes the one-liner to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
# Output is deterministic: the same line on every run.


def main():
    line = (
        "I renamed every variable to data2 because searching for any variable "
        "now finds it on the first try, and I have never once misspelled data2."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
