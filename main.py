import os

LINE = (
    "Day 3 of the 'five-minute fix': I have rewritten the login system, "
    "renamed the project, and now the original bug has seniority over me."
)


def main() -> None:
    # Gate: exactly one status line, short enough to read at a glance.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    assert len(LINE.split()) <= 30, len(LINE.split())
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
