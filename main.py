#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight -- make.fun entry.

Writes one short funny line, the midnight text a pillow would send
the person sleeping on it, to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. The line is a funny text a pillow might send you at midnight, and
   anything off that subject loses to any line about what your pillow
   would text you at midnight.
2. Funny decides it first: a real laugh, a sharp joke or a wry twist
   sits well above a line that only raises a smile.
3. The pillow stays in character, speaking with the voice of the
   thing you sleep on, so its complaint, nagging or tenderness sounds
   like it comes from there.
4. The line reaches its twist quickly and lands the last beat
   cleanly, with the closing period giving the punchline its snap.
5. The idea feels fresh, steering away from well-worn sleep jokes
   toward a specific, surprising observation.
A line that would work just as well on a greeting card or as a
caption for anything at all counts less than one that only a pillow
could send.

Field check (9,809 entries at build time, titles as proxy): the
saturated premises are the cool/cold side (627 'side', 279 'cold',
252 'cool'), drool (246), memory foam that remembers (232 'foam',
131 'remembers'), evidence and receipts (147, 66), neck support
(103), sleep-talking (102), pick-a-side / rotisserie (88, 79) and
the flip (87). Both candidates below avoid all of them.
"""

import os
import sys

CANDIDATE_A = (
    "Formal complaint: your 2 a.m. toast crumbs are still in my "
    "pillowcase, and I refuse to spend another night as a crouton."
)
# Candidate A (SELECTED): formal-complaint mechanism. One specific
# midnight detail only the pillow can know (2 a.m. toast crumbs still
# inside its case), a deadpan bureaucratic voice ("Formal complaint",
# "I refuse"), and the twist saved for the final word: the pillow has
# been sleeping as a crouton. 120 characters. Crumb premises appear
# in 3 of 9,809 field titles and the crouton angle in none.

CANDIDATE_B = (
    "Your left earbud has been in my pillowcase since March; I've "
    "heard 400 hours of true crime, and you're right to check the "
    "locks."
)
# Candidate B: quiet-threat / knowing-witness mechanism. The pillow
# reveals it has been listening to true-crime podcasts through the
# earbud lost in its case since March, and validates the sleeper's
# midnight lock-checking. 128 characters. REJECTED, narrowly: the
# lost-earbud premise already appears in 18 field titles (hostage
# and mystery framings), and its two-beat ending lands softer than
# Candidate A's single final-word snap (criterion 4).

ENTRY = CANDIDATE_A

# Competition gate limits for the entry text.
MAX_CHARS = 140


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all pass).
    Checks: 1-140 characters, not only white space, a single line
    with no newline characters, no leading/trailing whitespace, and
    a closing period, as the task requires.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    if not text.endswith("."):
        failures.append("closing-period: entry must end with a period")
    return failures


def check_entry():
    """Validate the selected entry and the runner-up, writing nothing.

    Returns 0 when both candidates pass the gate, 1 otherwise.
    Used by the --check mode so the entry can be verified locally
    without touching /output.
    """
    ok = True
    for name, text in (("selected", ENTRY), ("runner-up", CANDIDATE_B)):
        failures = validate_entry(text)
        byte_count = len(text.encode("utf-8"))
        if failures:
            ok = False
            for failure in failures:
                print(
                    "check %s FAILED: %s" % (name, failure),
                    file=sys.stderr,
                )
        else:
            print(
                "check %s OK: %d chars, %d bytes"
                % (name, len(text), byte_count)
            )
    return 0 if ok else 1


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check_entry())
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip verification: re-read the file and confirm it is
    # byte-identical to the selected entry, with no trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print(
            "round-trip FAILED: /output/entry.txt does not match "
            "the selected entry",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
