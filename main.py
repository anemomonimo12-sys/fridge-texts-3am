"""The Fridge Texts at 3AM — make.fun entry.

Writes ENTRY to /output/entry.txt (OUTPUT_PATH overrides, for local checks).
"""

import os

ENTRY = (
    "third visit tonight. the soup still isn't dinner, but it's been "
    "here since tuesday and it's starting to have plans."
)
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the stripped entry, failing loudly if it breaks the gate."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "one-line entry must stay on one line"
    assert len(cleaned) <= MAX_CHARS, f"{len(cleaned)} chars over cap {MAX_CHARS}"
    return cleaned


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY))


if __name__ == "__main__":
    main()
