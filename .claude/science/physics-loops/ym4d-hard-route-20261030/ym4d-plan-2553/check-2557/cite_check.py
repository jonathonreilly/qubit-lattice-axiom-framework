#!/usr/bin/env python3
"""Read-only check of the citations used in check.md sections 7-12.

For each entry (file key, first line, last line, phrase) the phrase must occur
inside the cited line range of the primary file.  On a miss the script prints
the lines where the phrase does occur, if any.  "show" entries print a short
excerpt around a keyword in the cited range so that an unquoted citation can be
read against the source.  Nothing is written except to standard output.
"""
import re
import sys
import unicodedata

LANE = "./.claude/science/physics-loops/ym4d-hard-route-20261030"
FILES = {
    "A": LANE + "/library/plan-2553-A-astra63.md",
    "PLAN": LANE + "/library/next-plan-2553-astra63.md",
    "C0": LANE + "/library/next-plan-2553-astra63-check.md",
    "R8": LANE + "/library/cmtev-contract-r8.md",
    "FINISH": LANE + "/FINISH.md",
    "BRIEF": "./BRIEF.txt",
}


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("*", "").replace("`", "")
    s = re.sub(r"\s+", " ", s)
    return s


def mask(s):
    s = re.sub(r"~[^/\s]+", "<home>", s)
    return s


def load(key):
    with open(FILES[key], encoding="utf-8") as fh:
        return fh.read().split("\n")


QUOTES = [
    ("PLAN", 211, 211, "a physical constant tending to zero in a later limit"),
    ("PLAN", 211, 211, "a bound on finitely many summands of A"),
    ("PLAN", 211, 211, "A new paid input has to be proved and checked with a consumer"),
    ("PLAN", 211, 211, "A replacement earns progress only if proved or checked strictly weaker"),
    ("PLAN", 211, 211, "No physical credit for the existence of (2), a favorable example, a bound on finitely many summands of A"),
    ("PLAN", 211, 211, "No endpoint is changed here"),
    ("PLAN", 212, 212, "If A already proves the joint claim, skip B"),
    ("PLAN", 212, 212, "send B only for checked A"),
    ("PLAN", 212, 212, "a common family"),
    ("PLAN", 212, 212, "a certified set of lower density θ>0"),
    ("PLAN", 212, 212, "a specified subset of levels on each of those radii"),
    ("PLAN", 212, 212, "whose total was previously unbounded in the estimate"),
    ("PLAN", 212, 212, "and is now uniformly bounded"),
    ("PLAN", 212, 212, "The sole residual for A must be the sum on the complementary levels on that same set."),
    ("PLAN", 212, 212, "B must bound the maximum on the certified set, retaining positive lower density, with the residual sum bound needed there still explicit. Do not multiply two marginal fractions."),
    ("PLAN", 212, 212, "Require Ac to certify that the surviving statement can use B as written."),
    ("PLAN", 212, 212, "If an author uses the local alternative §5.8"),
    ("PLAN", 212, 212, "On a plain open A or incompatible choices stop the allocation after Ac. Do not spend B as consolation."),
    ("PLAN", 304, 304, "the number of levels larger than the whole experiment is already unbounded"),
    ("PLAN", 427, 427, "an unbounded list of levels"),
    ("PLAN", 168, 168, "a specified contribution that could otherwise grow without limit"),
    ("PLAN", 168, 168, "No fixed number of summands"),
    ("PLAN", 168, 168, "earns that result"),
    ("PLAN", 312, 312, "even a scattered subset"),
    ("PLAN", 335, 335, "I have no Wilson bound on the frequency of those radii"),
    ("PLAN", 172, 172, "cannot earn B on its own"),
    ("PLAN", 213, 213, "One unproductive submission ends ordinary work on that line in this packet."),
    ("PLAN", 213, 213, "the first checked K2 or K3"),
    ("PLAN", 213, 213, "with exactly one identified repairable step, a proved surviving estimate and an unambiguous corrected obligation restoring the consumer"),
    ("PLAN", 213, 213, "No repair for mere openness"),
    ("PLAN", 215, 215, "At exhaustion report what came off the input list and what did not."),
    ("A", 12, 12, "I have no lower bound on how many levels the matched trajectory places in the paid sets"),
    ("A", 138, 138, "Nothing here certifies how many the actual Wilson law puts in it"),
    ("A", 303, 303, "I have no lower bound on the cardinality of the newly paid subset on the matched trajectory"),
    ("A", 412, 412, "matched-law count for the newly covered levels"),
    ("A", 343, 343, "Neither the top reference nor one fixed-ratio W band follows them down"),
    ("A", 316, 316, "no change of mark or witness"),
    ("R8", 53, 53, "Credit at scope is not by itself progress under rule 13 (d). By itself it advances no endpoint."),
]

# (file key, first line, last line, keyword or None, half-width)
SHOWS = [
    ("PLAN", 268, 268, "≤ 1", 110),
    ("C0", 39, 39, "1", 160),
    ("PLAN", 79, 79, None, 260),
    ("PLAN", 293, 293, "log", 130),
    ("PLAN", 384, 384, "16", 130),
    ("PLAN", 420, 420, "γ/2", 130),
    ("C0", 169, 169, "68", 130),
    ("PLAN", 75, 77, None, 200),
    ("PLAN", 184, 184, None, 420),
    ("PLAN", 214, 214, None, 420),
    ("PLAN", 464, 464, None, 260),
    ("PLAN", 504, 504, None, 260),
    ("PLAN", 508, 508, None, 260),
    ("PLAN", 510, 510, None, 260),
    ("C0", 55, 56, None, 260),
    ("A", 16, 16, None, 260),
    ("A", 18, 18, None, 260),
    ("A", 24, 24, None, 320),
    ("A", 106, 106, None, 260),
    ("A", 129, 129, None, 260),
    ("A", 140, 140, None, 260),
    ("A", 285, 290, None, 200),
    ("A", 305, 305, None, 200),
    ("A", 314, 314, None, 420),
    ("A", 322, 322, None, 260),
    ("A", 351, 351, None, 320),
    ("FINISH", 73, 73, None, 320),
    ("BRIEF", 15, 15, None, 320),
]


def main():
    cache = {k: load(k) for k in FILES}
    miss = 0
    print("== quoted phrases ==")
    for key, a, b, phrase in QUOTES:
        lines = cache[key]
        target = norm(phrase)
        block = norm(" ".join(lines[a - 1:b]))
        if target in block:
            print("OK   %s:%d  %s" % (key, a, phrase[:70]))
        else:
            miss += 1
            where = [i + 1 for i, ln in enumerate(lines) if target in norm(ln)]
            print("MISS %s:%d  %s   found at lines %s" % (key, a, phrase[:70], where))
    print("quoted phrases: %d, misses: %d" % (len(QUOTES), miss))
    print()
    print("== excerpts ==")
    for key, a, b, kw, width in SHOWS:
        lines = cache[key]
        for n in range(a, b + 1):
            ln = lines[n - 1]
            if kw is not None and kw in ln:
                p = ln.index(kw)
                lo = max(0, p - width)
                ex = ln[lo:p + len(kw) + width]
            else:
                ex = ln[:width]
            print("%s:%d | %s" % (key, n, mask(ex)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
