"""Episode One: The Strike That Pulls Bitcoin Home.

Writes one exact BTC price call for Friday, Dec 18, 2026, with one
concrete market reason, to /output/entry.txt.
"""
import os

ENTRY = (
    "$51,000 on Friday, Dec 18: that is max pain for $1.48B of Deribit "
    "options expiring 08:00 UTC, and dealer hedging pulls price toward "
    "it; invalid below $47,000."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back guard: the file on disk must match the entry exactly,
    # with no trailing newline or encoding drift.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("entry.txt read-back does not match ENTRY")


if __name__ == "__main__":
    main()
