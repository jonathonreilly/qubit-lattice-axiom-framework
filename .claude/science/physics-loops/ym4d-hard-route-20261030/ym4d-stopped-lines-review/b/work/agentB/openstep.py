import re, sys
first, last = int(sys.argv[1]), int(sys.argv[2])
cap = int(sys.argv[3]) if len(sys.argv) > 3 else 420
p = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
rows = {}
with open(p, encoding="utf-8") as f:
    for ln, line in enumerate(f, 1):
        m = re.match(r"^\| (\d+) \| `?([^`|]*)`? \|", line)
        if m:
            r = int(m.group(1))
            if first <= r <= last:
                rows[r] = (ln, m.group(2).strip(), line)
pat = re.compile(r"first unproved|first open|first failing|remains? open|OPEN|open step|[Nn]ext step|still needed|missing", re.I)
for r in sorted(rows):
    ln, name, line = rows[r]
    i = line.find("RESULT")
    t = line[i:] if i >= 0 else line
    sents = re.split(r"(?<=[.;:])\s+", t)
    hits = [s for s in sents if pat.search(s)]
    out = " // ".join(h[:cap] for h in hits[-3:])
    print(f"#{r} L{ln} [{name}] {out[:cap*2]}")
