"""One-line call: AI stocks vs Bitcoin over the next 12 months."""

LINE = (
    "AI stocks win the next 12 months: earnings can compound every quarter, "
    "while Bitcoin still needs a new buyer to believe harder than the last one."
)
MAX_CHARS = 180


def validate(text: str) -> str:
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    main()
