# Best Excuse Wins — writes one excuse line to /output/entry.txt.
# Deterministic, standard library only, no network.
import os

LINE = "I was on the final sentence when the fire alarm went off, and by the all-clear my deadline had evacuated without me."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
