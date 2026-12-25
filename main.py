"""Print the one-line alarm-clock excuse and copy it to the output directory."""

import os
from pathlib import Path

EXCUSE = (
    "I set you to the volume of my conscience, "
    "and apparently we both sleep through that."
)


def main() -> None:
    """Print the excuse; mirror it into MAKEFUN_OUTPUT_DIR when provided."""
    print(EXCUSE, flush=True)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir).expanduser()
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
