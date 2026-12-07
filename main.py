import os

# One original one-line excuse for being late to work, for make.fun's
# "One Line Only: The Late-for-Work Excuse Contest" bounty. The gate
# requires /output/entry.txt to be 1-120 UTF-8 characters, not only
# whitespace, with no trailing newline. This line is 116 characters.
# Twist: the cat did not just delay the narrator, it rewound the
# calendar, so the excuse flips lateness into being seven years early.
EXCUSE = "Sorry I'm late \u2014 my cat sat on my laptop and my calendar now thinks it's 2019, so I'm technically seven years early."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
