"""Write the stored one-line Bitcoin call to the grader output file."""

import os
from pathlib import Path


def validated_line(raw: str) -> str:
    """Return the stored call as one line inside the 1-160 character gate."""
    line = raw.strip()
    if not line:
        raise ValueError("line.txt is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line.txt must hold exactly one line")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters; gate allows 160")
    return line + "\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    text = validated_line((here / "line.txt").read_text(encoding="utf-8"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read back so a truncated or re-encoded write fails here, not at grading.
    written = target.read_bytes()
    if written.decode("utf-8") != text:
        raise ValueError("entry.txt read-back does not match the stored line")


if __name__ == "__main__":
    main()
