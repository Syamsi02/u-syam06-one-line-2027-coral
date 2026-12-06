#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry (program/v1, Python stdlib only).

Writes a single bold prediction about Bitcoin in 2027 to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
Deterministic: the same bytes on every run.
"""

from pathlib import Path

LINE = (
    "Bitcoin ends 2027 above $150,000, and the banks that buried it "
    "in December will sell it back to their clients as a safe haven."
)


def output_path() -> Path:
    """The harness mounts /output at grade time; fall back to a local
    output/ directory next to this file so the program is testable
    anywhere without depending on the working directory."""
    mounted = Path("/output")
    if mounted.is_dir() or _can_create(mounted):
        return mounted / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def _can_create(path: Path) -> bool:
    try:
        path.mkdir(parents=True, exist_ok=True)
        return True
    except OSError:
        return False


def main() -> None:
    text = LINE.strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
