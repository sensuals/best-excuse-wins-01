# Best Excuse Wins — writes one excuse line to /output/entry.txt.
# Deterministic, standard library only, no network.
import os

LINE = "My toddler renamed every file after snacks, and the deadline passed while I opened 'banana_final_v2', 'yogurt_FINAL' and 'cracker_v3'."


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
