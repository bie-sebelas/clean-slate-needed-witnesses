"""Clean Slate Needed Witnesses."""

import os
from pathlib import Path

ENTRY = (
    "I am out for New Year's Day until January 2 at 9:00 AM, so "
    "please ask Carlos Mendez how all 312 open tickets vanished at "
    "12:01 AM, since my clean slate apparently needed witnesses."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 280 characters, one sentence.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 190, len(ENTRY)
    assert "Carlos Mendez" in ENTRY
    assert "9:00 AM" in ENTRY and "312" in ENTRY and "12:01 AM" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("witnesses.")
    # Shape: a plain auto-reply first, the impossible ticket wipe
    # second, and the twist -- the clean slate needed witnesses,
    # so the sender is routing the blame to Carlos -- last.
    assert ENTRY.startswith("I am out for New Year's Day")
    assert ENTRY.index("312 open tickets vanished") < ENTRY.index(
        "clean slate apparently needed witnesses"
    )
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
