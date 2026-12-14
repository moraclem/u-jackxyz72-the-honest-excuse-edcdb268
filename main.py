"""The Honest Excuse.

Writes one line to /output/entry.txt: the excuse someone gives their
boss for missing a deadline, honest in a way that is slightly too
honest to be safe. Falls back to ./output/entry.txt when /output is
not writable. Deterministic, standard library only.
"""

from pathlib import Path

LINE = (
    'Sorry, I read your "no rush" on Monday as a legally binding '
    "promise and scheduled my panic for Friday."
)


def check_line(line: str) -> None:
    """Fail loudly if the line would break the entry gate.

    The gate wants UTF-8 text of 1-280 characters that is not only
    whitespace, on a single line. Checking here means a careless edit
    to LINE breaks the run instead of quietly shipping a bad entry.
    """
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate is 1-280")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def write_entry() -> Path:
    """Write the line, preferring /output and falling back to ./output."""
    check_line(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(LINE)} characters to {written}")
