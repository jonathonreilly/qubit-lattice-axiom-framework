import re, sys
p = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
want = [int(x) for x in sys.argv[2:]]
n = int(sys.argv[1])
rows = {}
with open(p, encoding="utf-8") as f:
    for ln, line in enumerate(f, 1):
        m = re.match(r"^\| (\d+) \| `?([^`|]*)`? \|", line)
        if m and int(m.group(1)) in want:
            rows[int(m.group(1))] = (ln, m.group(2).strip(), line)
for r in want:
    if r not in rows: continue
    ln, name, line = rows[r]
    hits = [m.start() for m in re.finditer(r"[Ff]irst unproved|FIRST UNPROVED|[Ff]irst open step|First unproved cubic", line)]
    if hits:
        s = line[hits[-1]:hits[-1]+n]
    else:
        i = line.find("RESULT"); s = line[i:i+n]
    print(f"#{r} L{ln} [{name}] {s}\n")
