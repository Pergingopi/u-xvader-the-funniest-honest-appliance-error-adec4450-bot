#!/usr/bin/env python3
"""The funniest honest appliance error message - one line a washing machine
shows its owner when the load is unbalanced.

Pure Python 3 standard library. The program writes one error message to
/output/entry.txt. No network, fully deterministic: the same code always
writes the same bytes.

The message (146 characters, NO trailing newline, so the file is exactly
146 bytes and safely inside the 1-200 character gate either way the gate
counts):

    ERROR E4: Unbalanced load. I have vibrated 3 cm toward the door and I am not stopping. Redistribute the laundry, or I move in with the neighbours.

Why this line: an unbalanced drum really does make a washer walk across
the floor, so the fault is honest; the machine reports it in its own flat,
put-upon voice; and the threat to move in with the neighbours is the
surprise, with no word explaining the joke.

Usage: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

MESSAGE = "ERROR E4: Unbalanced load. I have vibrated 3 cm toward the door and I am not stopping. Redistribute the laundry, or I move in with the neighbours."

# Gate: /output/entry.txt must be UTF-8, 1-200 characters, not only whitespace.
# The message is a fixed constant, but validate it anyway so a bad edit fails
# loudly instead of shipping an entry the gate rejects.
def validate_message(message):
    assert message and not message.isspace()
    assert 1 <= len(message) <= 200
    # Printable ASCII only (0x20-0x7E): this rejects control characters, DEL,
    # NBSP and other Unicode spaces, BOM, zero-width characters and lone
    # surrogates (which also fail the UTF-8 encode below).
    assert all(0x20 <= ord(ch) <= 0x7E for ch in message)
    return message.encode("utf-8")


validate_message(MESSAGE)


def write_entry(out_dir, data):
    """Write data to out_dir/entry.txt atomically via a staging file inside
    the output directory itself (never /tmp, so no cross-device rename), mode
    0644, then read the file back and verify the exact bytes landed."""
    final = os.path.join(out_dir, "entry.txt")
    tmp = os.path.join(out_dir, ".entry.txt.tmp.%d" % os.getpid())
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, final)
        os.chmod(final, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise
    with open(final, "rb") as f:
        if f.read() != data:
            raise RuntimeError("read-back mismatch in entry.txt")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(out_dir, validate_message(MESSAGE))


if __name__ == "__main__":
    main()
