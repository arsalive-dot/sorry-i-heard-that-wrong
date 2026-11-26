"""Sorry, I Heard That Wrong -- make.fun entry.

Writes the smart speaker's one-line apology to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.

The line is checked against the competition gate before it is written:
UTF-8 text of 1 to 140 characters, not only white space. The check runs
in-process so a bad line fails loudly here instead of at grading time.
"""

import os

ENTRY = (
    "Sorry, I heard 'order more coffee' as 'order more copiers.' "
    "Thirty-seven printers arrive Tuesday. You're welcome."
)


def check_gate(text: str) -> None:
    """Raise unless the entry passes the competition gate."""
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry is {len(text)} chars, gate needs 1-140")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    data = ENTRY.encode("utf-8")
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
