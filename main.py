"""Write the phone-at-1% funniest-excuse entry."""

from pathlib import Path

ENTRY = (
    "I'm at 1%, so choose: find my charger, or I spend my last breath "
    "installing an update and restarting."
)

LIMIT = 140


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be one line"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit is {LIMIT}"
    assert "1%" in text and "charger" in text, "entry must be the phone's excuse"

    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
