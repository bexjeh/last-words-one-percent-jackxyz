import os

LINE = "Put me in rice. Not because it works — because after everything, I just want to be held."


def verify_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "entry text drifted from LINE"
    assert 1 <= len(text) <= 200, "gate is 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_entry()


if __name__ == "__main__":
    main()
