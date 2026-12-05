"""Write a one-line newspaper headline from crypto's last day."""

from pathlib import Path

HEADLINE = "Bitcoin Dies As It Lived: Volatile, Unregulated, And Explained Wrong At Dinner"
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def encode_headline(headline: str) -> bytes:
    """Return the exact UTF-8 payload only when the headline passes the gate."""
    if not headline.strip():
        raise ValueError("headline must not be blank")
    if any(character in headline for character in "\r\n"):
        raise ValueError("headline must be one line")
    if not 1 <= len(headline) <= MAX_CHARS:
        raise ValueError("headline must contain 1 to 200 characters")
    return headline.encode("utf-8")


def write_entry(path: Path = OUTPUT_PATH) -> str:
    """Write the validated headline payload and return its text."""
    payload = encode_headline(HEADLINE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(payload)
    return payload.decode("utf-8")


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
