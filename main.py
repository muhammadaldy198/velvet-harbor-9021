# SPDX-License-Identifier: MIT
from pathlib import Path

LINE = "Nak, tasbih Ibu tinggal sembilan puluh sembilan, yang di pergelanganmu itu gelang."
# ponytail: single hardcoded line shipped; add configurability only if gate changes.
# The shipped sentence is spoken by the mother to her child.
# Its final word names the bracelet instead of the prayer beads.


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
