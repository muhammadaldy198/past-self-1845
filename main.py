from pathlib import Path

# One sentence, sent back to the exact minute before the click.

ENTRY = "Future you here: that 2:47am green candle on $MOONFROG is not a breakout, so do not 20x long it with the $1,840 rent money unless you want to spend eleven minutes begging a liquidation email to be a phishing scam."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
