"""Funniest One-Line Programmer Horoscope.

Writes a single one-line horoscope for a programmer to
/output/entry.txt.

Bounty gate (checked by ``validate_line`` before anything is written):
  * exactly one line -- no ``\\n`` or ``\\r`` anywhere in the text;
  * under 160 characters, i.e. 1 to 159 characters (this entry is 113);
  * not blank -- more than whitespace;
  * encodable as UTF-8, so the bytes on disk are exactly the text.

The file is written with no trailing newline, then read back and checked
byte-for-byte against ``LINE`` so a partial or corrupted write is caught
instead of silently submitted.

Standard library only. Deterministic: no network, no randomness, no clock.
"""

from pathlib import Path

LINE = (
    "This week Saturn squares your sprint board: every ticket you close "
    "will reopen itself, wearing a different title."
)

OUTPUT_PATH = Path("/output/entry.txt")

# Bounty limits for this entry: strictly under 160 characters.
MIN_LENGTH = 1
MAX_LENGTH = 159


def validate_line(line: str) -> None:
    """Fail loudly if ``line`` would break the one-line, under-160-char gate.

    Raises ``ValueError`` with a specific message naming the failed rule,
    so a bad entry is never written out as if it were fine.
    """
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line (no newline characters)")
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry must be valid UTF-8: {exc}") from exc


def write_entry(line: str, path: Path = OUTPUT_PATH) -> None:
    """Write ``line`` to ``path`` with no trailing newline, then verify it.

    The read-back check guarantees the file on disk is byte-for-byte the
    validated line -- a short write or encoding slip fails here, not later.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8", newline="")
    with path.open("r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("verification failed: entry.txt differs from LINE")


def main() -> None:
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
