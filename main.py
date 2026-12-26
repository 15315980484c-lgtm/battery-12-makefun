"""Write the battery's one-line excuse to /output/entry.txt."""

from pathlib import Path

LINE = "I didn't die at 12%; I resigned after you spent my last power watching a 20-minute video called 'How to Save Phone Battery.'"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"Could not write {OUTPUT_PATH}: {exc}")
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
