from pathlib import Path

CALL = "SOL's lowest in the next 24 hours: $57.50"
REASON = (
    "the slide from $60.06 keeps grinding lower on thin books with no bid "
    "stepping in, and the $57 shelf is the last line before sellers chase "
    "stops below it."
)
ENTRY = f"{CALL} \u2014 {REASON}"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
