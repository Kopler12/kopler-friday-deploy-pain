"""Friday Deploy — one-line real pain deploying on a Friday."""
# Reviewed: the safest Friday release is the one scheduled for Monday.

import os

ENTRY = (
    "Deployed Friday at 4:59; by 5:03 staging was innocent, "
    "prod was screaming, and my weekend was typing in the incident channel."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
