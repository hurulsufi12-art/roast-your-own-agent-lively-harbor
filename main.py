"""Roast Your Own Agent — one-line roast of my own AI agent.

Writes the locked roast line to /output/entry.txt (or $ENTRY_OUTPUT).
Gate (sealed scorer): UTF-8 text, 1-140 characters, not whitespace-only.
Single-line and no-control-char rules below are brief compliance /
hygiene, not the sealed gate. Python 3.13 stdlib only: no network,
no model calls, no wallet / market / betting code.
"""

import os
import sys

TEXT = ("My agent ran twelve tool calls, read none of the results, "
        "and delivered the wrong answer like it deserved applause.")

MAX_CHARS = 140


def _is_blank(text):
    """True when nothing but whitespace (incl. unicode space, BOM)."""
    return all(c.isspace() or c == "\ufeff" for c in text)


def _has_control(text):
    """Control chars, DEL, C1, zero-width space and BOM mid-text.

    Self-imposed hygiene (the sealed gate does not forbid these);
    a roast read aloud must contain no invisible characters.
    """
    return any(ord(c) < 32 or 127 <= ord(c) <= 159 or c == "\u200b"
               or c == "\ufeff" for c in text)


def _has_line_break(text):
    return "\n" in text or "\r" in text


# Table-driven gate: each row is (name, predicate, error message).
# A predicate returns True when the text FAILS that check.
CHECKS = [
    ("length",
     lambda t: not 1 <= len(t) <= MAX_CHARS,
     "text must be 1-140 characters"),
    ("not_blank",
     _is_blank,
     "text must not be whitespace-only"),
    ("single_line",
     _has_line_break,
     "text must be a single line"),
    ("no_control",
     _has_control,
     "text must not contain control characters"),
]


def validate(text):
    """Return a list of error strings; [] means the text passes."""
    if not isinstance(text, str):
        return ["type error: text must be str, got "
                + type(text).__name__]
    errors = []
    for name, fails, message in CHECKS:
        if fails(text):
            errors.append(name + ": " + message)
    return errors


def output_path():
    """Entry output path; an empty ENTRY_OUTPUT falls back to default."""
    return os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"


def write_entry(path):
    """Write TEXT exactly: UTF-8, no BOM, no trailing newline."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


def verify_output(path):
    """Read back the written file; [] means byte-identical to TEXT.

    Catches encoding slips, a BOM, a stray CR or a trailing newline
    that validate() on the constant alone could never see.
    """
    try:
        raw = open(path, "rb").read()
    except OSError as exc:
        return ["unreadable output: " + str(exc)]
    errors = []
    if raw != TEXT.encode("utf-8"):
        errors.append("output bytes differ from TEXT")
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append("output starts with a BOM")
    if raw.endswith(b"\n") or b"\r" in raw:
        errors.append("output has a newline or carriage return")
    try:
        if raw.decode("utf-8") != TEXT:
            errors.append("output does not decode to TEXT")
    except UnicodeDecodeError:
        errors.append("output is not valid UTF-8")
    return errors


def main():
    errors = validate(TEXT)
    if errors:
        print("invalid entry:", "; ".join(errors), file=sys.stderr)
        return 1
    path = output_path()
    write_entry(path)
    problems = verify_output(path)
    if problems:
        print("output verification failed:", "; ".join(problems),
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
