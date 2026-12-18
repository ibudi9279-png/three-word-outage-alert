#!/usr/bin/env python3
"""Three-word production outage alert entry.

Candidate selection: I drafted 20+ alerts and threw away the first-thought
stock lines thousands of entrants will use (Deploy Broke Prod, Prod Is Down,
Pager Going Off, DNS Did It, Friday Deploy Again). The survivors each put a
named actor, a fresh verb, and a shameful consequence inside the three words
before the parenthesis, with the parenthetical carrying one specific,
rare detail instead of explaining the joke: an intern renaming 12,000 users
to Greg, a twice-banned Dave deleting the ban list, marketing emailing
everyone twice with subject TEST, a negative price paying shoppers.

The winner is the grandma: she is not a victim of the outage, she acts --
kindly, irreversibly, and still going -- because the admin password was
'admin123'. Revision after first test: past-tense 'she refunded 63
strangers' read like a closed incident report, so it became present-perfect
with the exact damage attached -- 'she's refunded 63 strangers $2,847' --
which keeps the pager live and gives finance a number to faint over.
Actor, aib (the password), consequence (63 refunds, $2,847) and a warm
two-word close ('bless her') all land in one read, and no other alert in
the field is likely to share that exact scene.
"""

import os
import sys

LINE = "Grandma Found Admin (password 'admin123'; she's refunded 63 strangers $2,847, bless her)"


def validate(line: str) -> None:
    """Gate guard: 1-140 chars, single line, exactly three words before '('."""
    if not line.strip():
        sys.exit("entry is blank")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if not 1 <= len(line) <= 140:
        sys.exit(f"entry length {len(line)} outside 1-140")
    head, sep, tail = line.partition(" (")
    if not sep or not tail.endswith(")"):
        sys.exit("entry needs a parenthetical reason")
    if len(head.split()) != 3:
        sys.exit(f"alert must be exactly three words, got {len(head.split())}: {head!r}")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline


if __name__ == "__main__":
    main()
