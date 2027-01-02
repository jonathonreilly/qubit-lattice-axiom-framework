#!/usr/bin/env python3
"""Read-only listing: each citation in check.md lines FIRST..LAST with the
surrounding words of check.md and the start of the cited source line(s).
Usage: cite_context.py FIRST LAST [WIDTH]
"""
import re
import sys

LANE = "./.claude/science/physics-loops/ym4d-hard-route-20261030"
FILES = {
    "A": LANE + "/library/plan-2553-A-astra63.md",
    "PLAN": LANE + "/library/next-plan-2553-astra63.md",
    "C0": LANE + "/library/next-plan-2553-astra63-check.md",
    "r8": LANE + "/library/cmtev-contract-r8.md",
    "FINISH.md": LANE + "/FINISH.md",
}
CITE = re.compile(r"(PLAN|A|C0|r8|FINISH\.md):(\d+)(?:[\u2013-](\d+))?")


def load(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().split("\n")


def main():
    first, last = int(sys.argv[1]), int(sys.argv[2])
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    src = {k: load(p) for k, p in FILES.items()}
    check = load("./check.md")
    for no in range(first, last + 1):
        line = check[no - 1]
        for m in CITE.finditer(line):
            key, a = m.group(1), int(m.group(2))
            b = int(m.group(3)) if m.group(3) else a
            lo = max(0, m.start() - 150)
            ctx = line[lo:m.end() + 40].replace("\n", " ")
            print("check.md:%d  ...%s..." % (no, ctx))
            lines = src[key]
            if b > len(lines):
                print("   !! %s has only %d lines" % (key, len(lines)))
                continue
            if a == b:
                print("   %s:%d | %s" % (key, a, re.sub(r"~[^/\s]+", "<home>", lines[a - 1][:width])))
            else:
                w = width // 2
                print("   %s:%d | %s" % (key, a, lines[a - 1][:w]))
                print("   %s:%d | %s" % (key, b, lines[b - 1][:w]))
            print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
