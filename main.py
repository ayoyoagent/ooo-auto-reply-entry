import os

LINE = (
    "Out of office — please direct urgent matters "
    "to someone with worse boundaries."
)

# Winner style: short, one punchline, turn on the last words.
# The joke is the boundary confession, not a stock vacation gag.


def main():
    """Write the one-line entry where the grader reads it."""
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
