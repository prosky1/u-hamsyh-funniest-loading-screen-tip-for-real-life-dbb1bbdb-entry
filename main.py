"""Write one loading-screen tip for surviving everyday adult life."""

from pathlib import Path


TIP = (
    "Tip: adulthood is just refilling the inbox, laundry basket, and fridge "
    "— save before rent day, because the boss fight respawns every 30 days."
)


def output_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def validate_tip(tip: str) -> None:
    """Guard the bounty limits before anything is written.

    The tip must be one sentence of at most 25 words and fit the
    scorer gate of 1 to 160 UTF-8 characters.
    """
    words = tip.split()
    if not 1 <= len(words) <= 25:
        raise ValueError(f"tip must be 1-25 words, got {len(words)}")
    if not 1 <= len(tip) <= 160:
        raise ValueError(f"tip must be 1-160 characters, got {len(tip)}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be a single sentence ending in a period")
    if "\n" in tip or tip != tip.strip():
        raise ValueError("tip must be one clean line with no outer padding")


def main() -> None:
    validate_tip(TIP)
    target = output_path()
    target.write_text(TIP, encoding="utf-8")
    print(TIP)


if __name__ == "__main__":
    main()
