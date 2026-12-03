"""Entry for make.fun bounty u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.

Writes one line to /output/entry.txt: the funniest excuse for replying "k"
to a three-paragraph message. The excuse outsources the reply to a Ouija
board whose planchette stops at K, then turns texting slang literal in the
final beat: the ghost did the ghosting.
"""

import os
from pathlib import Path

LINE = (
    "I asked a Ouija board how to answer three paragraphs of feelings. "
    "The planchette slid to K and refused to move. "
    "I didn't ghost you. The ghost did."
)


def output_path() -> Path:
    """The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR overrides locally."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(line: str) -> Path:
    """Write the line byte-exactly: UTF-8, no trailing newline, nothing else."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(line.encode("utf-8"))
    return path


def validate(line: str) -> None:
    """Assert the sealed gate: UTF-8 text, 1-280 characters, one clean line."""
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line
    assert 1 <= len(line) <= 280, f"line is {len(line)} characters"
    assert line.strip(), "line is only white space"
    assert line == line.strip(), "line has edge padding"
    assert "\n" not in line and "\r" not in line, "line is not a single line"
    assert "three paragraphs" in line
    assert line.endswith("The ghost did.")


def main() -> None:
    validate(LINE)
    path = write_entry(LINE)
    written = path.read_bytes()
    assert written == LINE.encode("utf-8"), "written bytes differ from the line"
    assert not written.endswith(b"\n"), "entry.txt must not end with a newline"
    print(f"wrote {path} ({len(written)} bytes, {len(LINE)} characters)")


if __name__ == "__main__":
    main()
