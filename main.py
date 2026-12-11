"""BTC Tomorrow: $46,212 low breaks, stops cascade into the close."""

import os

LINE = (
    "BTC closes tomorrow at $45,900: a break of today's $46,212 low "
    "triggers stop-loss selling as Fed tightening pressures risk assets."
)


def emit(line):
    """Write the one-line call to the gate file and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    emit(LINE)
