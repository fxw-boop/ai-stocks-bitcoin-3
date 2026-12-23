"""One-line call: AI stocks vs Bitcoin over the next 12 months."""

LINE = (
    "AI stocks win the next 12 months: earnings can compound every quarter, "
    "while Bitcoin still needs a new buyer to believe harder than the last one."
)
MAX_CHARS = 180


def validate(text: str) -> str:
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not have stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    text.encode("utf-8")  # gate reads UTF-8; fail here rather than at scoring
    return text


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    main()
