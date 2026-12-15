"""One-line Friday deploy entry: dentist chair variant."""

import os

ENTRY = (
    "I deployed Friday in the dentist chair, mouth full of metal; "
    "4 alerts in, he read my flinching as yes to a root canal."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
