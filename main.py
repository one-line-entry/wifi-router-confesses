from pathlib import Path

ENTRY = (
    "I don't die at midnight; I faint from carrying your entire family's "
    "'just one more episode' on my back."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
