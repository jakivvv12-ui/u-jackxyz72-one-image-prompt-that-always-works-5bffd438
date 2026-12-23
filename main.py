import os

TEXT = (
    "[subject], golden-hour light, 35mm film grain, shallow focus, one long diagonal shadow\n"
    "Forces: one long diagonal shadow."
)


def main():
    lines = [ln.strip() for ln in TEXT.splitlines() if ln.strip()]
    assert len(lines) == 2 and 1 <= len("\n".join(lines)) <= 140
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
