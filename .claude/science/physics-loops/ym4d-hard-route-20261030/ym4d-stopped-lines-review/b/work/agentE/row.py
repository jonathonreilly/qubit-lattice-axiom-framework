import sys,re
F="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
lines=open(F,encoding='utf-8',errors='replace').read().split('\n')
want=sys.argv[1:]
maxc=None
if want and want[0].startswith('-m'):
    maxc=int(want[0][2:]); want=want[1:]
for i,l in enumerate(lines,1):
    m=re.match(r'\|\s*([0-9]+[A-Za-z0-9]*)\s*\|',l)
    if m and m.group(1) in want:
        t=l if maxc is None else l[:maxc]
        print(f'--- line {i} len {len(l)}')
        print(t)
        print()
