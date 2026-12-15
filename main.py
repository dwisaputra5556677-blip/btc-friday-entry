from pathlib import Path

ENTRY = (
    "$44,850 — after sliding from $47.6k with sellers defending "
    "$46k, Friday likely chops lower before any real bounce."
)


def validate(entry: str) -> str:
    if not entry or chr(10) in entry or len(entry) > 160:
        raise ValueError("entry must be one line of at most 160 characters")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
