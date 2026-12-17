"""Write three short steps that save the edible top of scorched rice."""

import os
import sys
from pathlib import Path

TEXT = "Take the pot off the burner straight away. Spoon the good rice into a bowl, keeping an inch clear of the brown. Burnt rice keeps getting bitter while it sits, even off the heat, so don't leave it in the pot."


def output_dir() -> str:
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            return value
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
