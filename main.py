import os

ENTRY = (
    "Sorry — Dave read the Q3 spreadsheet like a bedtime story, and "
    "I woke at 'any questions?' with my notebook drool-watermarked."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
