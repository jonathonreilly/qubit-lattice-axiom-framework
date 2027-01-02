import re,sys
P="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
lo,hi=int(sys.argv[1]),int(sys.argv[2]); W=int(sys.argv[3]) if len(sys.argv)>3 else 420
pat=re.compile(r'(first unproved|unproved step|first unpaid|first open|remains? open|remain unproved|first missing|next step|next target|first failing|Still open|OPEN:|stays open|not proved|unproved)',re.I)
rows={}
for i,l in enumerate(open(P,encoding='utf-8',errors='replace'),1):
    m=re.match(r'\|\s*(\d+)\s*\|\s*`?([^|`]*)`?\s*\|',l)
    if m: rows.setdefault(int(m.group(1)),[]).append((i,m.group(2).strip(),l))
for n in range(lo,hi+1):
    if n not in rows: continue
    for i,name,l in rows[n]:
        ms=list(pat.finditer(l))
        if not ms: print(f"--- {n} L{i} {name}: [no hit] ...{l[-220:].strip()}"); continue
        # choose 'first unproved' preferentially, last occurrence
        pref=[m for m in ms if re.match(r'first (unproved|unpaid|open|missing)',m.group(0),re.I)]
        m=(pref or ms)[-1]
        s=max(0,m.start()-60); print(f"--- {n} L{i} {name}: ...{l[s:m.start()+W].strip()}")
