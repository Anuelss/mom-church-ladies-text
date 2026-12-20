"""Write one mom-text one-liner for the make.fun entry."""

import os
from pathlib import Path


LINE = (
    "HI HONEY ITS MOM. I DID NOT MEAN TO SEND THE CHURCH LADIES "
    "YOUR BREAKUP TEXT. THEY SAY HE WAS UGLY ANYWAY. LOVE, MOM"
)


def main() -> None:
    """Write the single entry line to the output directory."""
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
