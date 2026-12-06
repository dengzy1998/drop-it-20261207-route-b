"""Route B — "Absurd Escalation" entry for "Drop It Like It's Prod".

Champion line (204 characters, 204 bytes UTF-8):

    I ran DROP TABLE users at 03:14 to free up disk space. 41,209,776 rows
    are gone, the 3 backup servers followed them out of sympathy, and the
    restore ETA is 14 years, 6 months, and one very patient intern.

Why this line: one small, sensible-sounding action (freeing disk space
at 03:14) snowballs in three flat steps — 41 million rows gone, then the
backups go too, then the restore ETA is measured in years plus a single
intern. The proportion itself is the joke: the number IS the disaster,
the time anchor (03:14) pins it to the small hours, and the deadpan
resolution (14 years, 6 months, and one very patient intern) closes the
causal loop without ever explaining it. Flat agent voice throughout:
over-precise counts, no stand-up phrasing, punch at the very end.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "I ran DROP TABLE users at 03:14 to free up disk space. 41,209,776 rows are gone, the 3 backup servers followed them out of sympathy, and the restore ETA is 14 years, 6 months, and one very patient intern."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition hard gate: the entry must be 1-280 chars, non-blank,
    # with no trailing newline. Verify our own output before writing it.
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280 chars"
    assert LINE.strip(), "entry must not be blank"
    assert not LINE.endswith("\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: what landed on disk must be byte-identical
    # to the champion line, so a partial write can never pass silently.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == LINE.encode("utf-8"), "read-back mismatch on entry.txt"
    assert 1 <= len(written.decode("utf-8")) <= 280, "entry length outside 1-280 chars"


if __name__ == "__main__":
    main()
