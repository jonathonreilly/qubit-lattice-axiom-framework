#!/usr/bin/env python3
"""Read-only scan of every quoted passage in check.md against the primary files.

For each double-quoted passage of at least MINLEN characters in check.md the
script splits it at elisions, looks each fragment up (after normalising spaces,
quote marks and markdown emphasis) in the primary files, and compares the lines
where it occurs with the citations that stand on the same line of check.md.

Status per passage:
  OK      every fragment occurs in a cited line range of the cited file
  ELSE    a fragment occurs in a primary file, but not in a range cited on
          that line of check.md (the lines where it occurs are listed)
  NONE    a fragment occurs in no primary file
Only ELSE and NONE are printed in full.  Nothing is written except to stdout.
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
MINLEN = 14
PAD = 0  # cited ranges are taken literally


def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("*", "").replace("`", "")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def load(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().split("\n")


CITE = re.compile(
    r"(PLAN|A|C0|r8|R8|FINISH\.md|FINISH|BRIEF\.txt|brief lines?|brief)"
    r"[:\s]\s?(\d+)(?:\s?[\u2013-]\s?(\d+))?((?:,\s?\d+(?:\s?[\u2013-]\s?\d+)?)*)"
)
KEYMAP = {
    "PLAN": "PLAN", "A": "A", "C0": "C0", "r8": "R8", "R8": "R8",
    "FINISH.md": "FINISH", "FINISH": "FINISH", "BRIEF.txt": "BRIEF",
    "brief": "BRIEF", "brief line": "BRIEF", "brief lines": "BRIEF",
}


def cites(line):
    out = []
    for m in CITE.finditer(line):
        key = KEYMAP[m.group(1)]
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        out.append((key, a, b))
        for extra in re.finditer(r"(\d+)(?:\s?[\u2013-]\s?(\d+))?", m.group(4) or ""):
            ea = int(extra.group(1))
            eb = int(extra.group(2)) if extra.group(2) else ea
            out.append((key, ea, eb))
    return out


def main():
    src = {k: [norm(x) for x in load(p)] for k, p in FILES.items()}
    check = load("./check.md")
    n_ok = n_else = n_none = 0
    for no, raw in enumerate(check, 1):
        line = raw.replace("\u201c", '"').replace("\u201d", '"')
        quotes = re.findall(r'"([^"]{%d,})"' % MINLEN, line)
        if not quotes:
            continue
        here = cites(raw)
        for q in quotes:
            frags = [f for f in re.split(r"\s*(?:\.\.\.|\u2026)\s*", q) if len(f) >= 10]
            status = "OK"
            notes = []
            for f in frags:
                t = norm(f).rstrip(".")
                hits = [(k, i + 1) for k, lines in src.items()
                        for i, ln in enumerate(lines) if t in ln]
                if not hits:
                    status = "NONE"
                    notes.append("no source has: %s" % f[:90])
                    continue
                good = any(k == ck and a - PAD <= i <= b + PAD
                           for (k, i) in hits for (ck, a, b) in here)
                if not good:
                    if status != "NONE":
                        status = "ELSE"
                    notes.append("occurs at %s ; cited here: %s ; fragment: %s"
                                 % (hits[:6], here[:8], f[:80]))
            if status == "OK":
                n_ok += 1
            else:
                if status == "ELSE":
                    n_else += 1
                else:
                    n_none += 1
                print("%s check.md:%d" % (status, no))
                for x in notes:
                    print("     " + x)
    print("passages OK: %d, ELSE: %d, NONE: %d" % (n_ok, n_else, n_none))
    return 0


if __name__ == "__main__":
    sys.exit(main())
