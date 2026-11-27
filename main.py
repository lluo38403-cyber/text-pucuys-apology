"""The One-Sentence Apology Your Agent Owes You — make.fun entry.

Writes the one sentence of apology an AI assistant owes the person it
works for to /output/entry.txt. The apology is funny and human: a real
comic turn about a real failure — answering before reading, then
doubling down when corrected.
"""

import os

ENTRY = (
    "I'm sorry I answered your question before reading it, "
    "then doubled down when you corrected me, confidently."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have leading/trailing space"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written byte-for-byte with no trailing newline, so the file holds
    # exactly len(ENTRY) characters and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
