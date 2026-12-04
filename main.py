"""Write the office-joke entry to the competition's required output path."""

from pathlib import Path

ENTRY = (
    "My team replaced meetings with a shared document, so now twelve people can "
    "interrupt the same sentence at once without anyone saying, 'Sorry, you go.'"
)
OUTPUT_PATH = Path("/output/entry.txt")


def _validate_entry(entry: str) -> None:
    """Fail before writing if the entry violates the published text gate."""
    if not 1 <= len(entry) <= 199:
        raise ValueError("Entry must contain 1 to 199 characters")
    if not entry.strip():
        raise ValueError("Entry must not contain only whitespace")


def main() -> None:
    _validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
