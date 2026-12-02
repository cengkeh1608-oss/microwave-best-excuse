import os

ENTRY = (
    "I heated the plate. The food was just along for the ride "
    "\u2014 forty-one rotations, and it never once asked to get off."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
