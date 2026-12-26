from pathlib import Path
import re
p=Path('.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md')
pat=re.compile(r'kill|killed|refut|FAILS|fails|counterexample|obstruction|wrong|does not close|doesn.t close|cannot close|failed|failure|no-go|no room|not pass|false',re.I)
rows=[]
for n,line in enumerate(p.read_text().splitlines(),1):
    m=re.match(r'^\|\s*(\d{1,4})\s*\|',line)
    if m and int(m.group(1))<=999 and pat.search(line):
        name=re.search(r'^\|\s*\d+\s*\|\s*`?([^|`]+)',line).group(1).strip()
        terms=sorted({hit.group(0).lower() for hit in pat.finditer(line)})
        rows.append((int(m.group(1)),n,name,','.join(terms)))
for row,ln,name,terms in rows:
    print(f'{row}\tline {ln}\t{name}\t{terms}')
print(f'SCREENED_MATCHES={len(rows)}')
