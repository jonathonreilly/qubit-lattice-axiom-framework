import re,io,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
root=B+"record/ym4d-exercise-1208/committee-snapshot/"
p=re.compile(r'\b(defer(red)?|not commissioned|second choice|in reserve|held back|not briefed|unbriefed|no brief|not launched|kept back|reserve item|if a slot|if budget|later phase|parked|not selected|runner-up|next in line|backlog)\b',re.I)
for d,ds,fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md') or 'dispatch' in f or 'brief' in f: continue
        q=os.path.join(d,f); s=io.open(q,encoding='utf-8',errors='replace').read()
        last=-9**9
        for m in p.finditer(s):
            if m.start()-last<350: continue
            last=m.start(); ln=s.count("\n",0,m.start())+1
            print("[%s L%d] %s"%(q[len(root):],ln," ".join(s[max(0,m.start()-230):m.end()+260].split())))
