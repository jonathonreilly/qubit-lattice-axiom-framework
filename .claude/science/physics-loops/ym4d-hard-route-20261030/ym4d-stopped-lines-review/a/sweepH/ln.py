# usage: python3 -I ln.py MAXCHARS KEY:LINE[,LINE..] ...   KEY in G,P,S,R2,T,F/<name>,L/<name>
import sys,re
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
L=B+"_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/"
T=B+"_astra-thread/research/mass-gap/ym4d-20261215/"
def path(k):
    if k=="G": return L+"GOAL.md"
    if k=="P": return L+"parts/gap.md"
    if k=="S": return L+"parts/gap--slow-sectors.md"
    if k=="R2": return B+"work/thread-readme2.txt"
    if k=="T": return T+"README.md"
    if k.startswith("F/"): return T+"followup/"+k[2:]
    if k.startswith("L/"): return L+k[2:]
    if k.startswith("T/"): return T+k[2:]
    return B+k
def strip(s): return re.sub(r'\]\([^)]*\)',']',s).replace('[','').replace(']','')
m=int(sys.argv[1])
for a in sys.argv[2:]:
    k,ls=a.rsplit(":",1)
    tx=open(path(k),encoding='utf-8',errors='replace').read().split('\n')
    for part in ls.split(','):
        if '-' in part: x,y=map(int,part.split('-'))
        else: x=y=int(part)
        for i in range(x,y+1):
            s=strip(tx[i-1])
            if s.strip(): print(f"{k}:{i}: {s[:m]}")
