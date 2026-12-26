# usage: python3 -I q.py WIDTH PHRASE...   searches the key texts with markdown links stripped
import sys,re,os,glob
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
L=B+"_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/"
F=B+"_astra-thread/research/mass-gap/ym4d-20261215/followup/"
T=B+"_astra-thread/research/mass-gap/ym4d-20261215/"
KEY=[("G",L+"GOAL.md"),("P",L+"parts/gap.md"),("S",L+"parts/gap--slow-sectors.md"),("R2",B+"work/thread-readme2.txt")]
def strip(s): return re.sub(r'\]\([^)]*\)',']',s).replace('[','').replace(']','')
W=int(sys.argv[1]); files=list(KEY)
extra=os.environ.get("X","")
if extra:
    for g in extra.split(";"):
        for p in sorted(glob.glob(B+g)): files.append((p.replace(B,"").replace("_astra-thread/research/mass-gap/ym4d-20261215/followup/","F/").replace("_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/","L/"),p))
if os.environ.get("ONLY"): files=files[4:]
txt=[(k,[strip(l) for l in open(p,encoding='utf-8',errors='replace').read().split('\n')]) for k,p in files]
for ph in sys.argv[2:]:
    n=0
    for k,ls in txt:
        for i,l in enumerate(ls,1):
            j=l.lower().find(ph.lower())
            if j>=0:
                n+=1
                if n<=8: print(f"<{ph[:28]}> {k}:{i}: ..{l[max(0,j-W):j+len(ph)+W]}..")
    if n==0: print(f"<{ph}> NONE")
    elif n>8: print(f"   ({n} hits in all)")
