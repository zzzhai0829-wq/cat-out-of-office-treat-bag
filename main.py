#!/usr/bin/env python3
"""The cat's out-of-office auto-reply: print it and save it as the entry."""

from pathlib import Path

ENTRY = (
    "Out of office: my human — the tall can-opener — is on vacation; "
    "for urgent matters, shake the treat bag, and if I don't come, "
    "it wasn't urgent."
)


def main() -> None:
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
