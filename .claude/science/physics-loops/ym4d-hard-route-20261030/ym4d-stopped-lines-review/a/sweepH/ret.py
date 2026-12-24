# all sentences with retire/abandon/reject/drop/stop/deprioritize in the route files
import re,glob,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
L=B+"_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/"
fs=[("G",L+"GOAL.md"),("P",L+"parts/gap.md"),("S",L+"parts/gap--slow-sectors.md")]
fs+=[(os.path.relpath(p,L),p) for p in sorted(glob.glob(L+"parts/*.md")) if not p.endswith(("/gap.md","gap--slow-sectors.md"))]
fs+=[(os.path.relpath(p,L),p) for p in sorted(glob.glob(L+"prior/round*.md"))]
rx=re.compile(r'\b(retire|retired|abandon|abandoned|reject|deprioriti[sz]e|give up|drop the|dropped|leave this|stop using|no longer pursue|set aside|discard the route)\b',re.I)
n=0
for k,p in fs:
    for i,l in enumerate(open(p,encoding='utf-8',errors='replace'),1):
        l=re.sub(r'\]\([^)]*\)',']',l)
        for s in re.split(r'(?<=[.!?])\s+',l):
            if rx.search(s):
                n+=1; print("%s:%d %s"%(k,i,s.strip()[:260]))
print(n)
