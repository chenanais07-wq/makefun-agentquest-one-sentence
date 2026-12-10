# SPDX-License-Identifier: MIT
"""AgentQuest passport-stamp entry."""

from pathlib import Path

ENTRY = (
    "Turn every finished quest into a shareable passport stamp, "
    "so users recruit their friends just to show off where their agent has been."
)


def emit_entry(destination: Path = Path("/output/entry.txt")) -> None:
    """Write the entry to *destination* (creating parents) and print it."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


def main() -> None:
    emit_entry()


if __name__ == "__main__":
    main()
