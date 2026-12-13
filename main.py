"""Write one deadpan excuse for being late to the output file."""

import os

LINE = (
    "Sorry I'm late — Mrs. Alvarez's 14 garden gnomes picketed my driveway "
    "for shorter hours, and as their elected negotiator, I couldn't cross the line."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
