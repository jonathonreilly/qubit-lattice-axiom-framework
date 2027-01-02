# checks every  [ALIAS:line] "quote"  in R04.md against the source line
import re,os,sys
root="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
A={"CC":"library/cmtep-crux-carbon.md","PC":"library/cmtep-pinned-clusters.md","KPC":"library/cmtep-check-pinned-clusters.md",
"KCC":"library/cmtep-check-crux-carbon.md","FF":"library/cmter-check-flat-flow.md","GK":"library/cmter-crux-grok-4.7.md",
"CL":"library/cmteu-check-coarse-links.md","KS":"library/cmteu-kernel-seed.md","OD":"library/cmteu-owner-decisions-neon.md",
"SH":"library/cmteu-sparse-haar.md","KSH":"library/cmteu-check-sparse-haar.md","KKS":"library/cmteu-kernel-seed-check.md",
"A63":"library/cmtew-crux-gpt-6.3-astra.md","KA63":"library/cmtew-crux-gpt-6.3-astra-check.md","LE":"library/cmteq-low-energy-complement.md",
"PRT":"library/cmtep-periodic-return-tail.md","TR":"ym4d-method-transfer-astra63/transfer.md","LOG":"FINISH.md",
"CCUT":"library/cmteo-complete-cuts.md","KCUT":"library/cmteo-check-complete-cuts.md","OQ":"library/cmteq-owner-decisions-neon.md",
"OS":"library/cmtes-owner-decisions-neon.md","CAMP":"library/cmteu-campaign.md","KCAMP":"library/cmteu-campaign-check-1.md",
"OV":"library/cmtev-owner-decisions-neon.md","FA":"ym4d-fresh-attack-astra63/build.md","FB":"ym4d-fresh-attack-b-astra63/build.md",
"LINK":"ym4d-link-cov-astra63/solution.md","CUBE":"ym4d-cube-attack-astra63/solution.md","TS":"ym4d-two-slab-astra63/solution.md"}
extra=os.path.join(os.path.dirname(os.path.abspath(__file__)),"alias.txt")
if os.path.exists(extra):
    for l in open(extra):
        if "=" in l: k,v=l.strip().split("=",1); A[k]=v
cache={}
t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","R04.md"),encoding="utf-8").read()
bad=0;n=0
for m in re.finditer(r"\[([A-Z0-9]+):(\d+)\] \"([^\"]+)\"",t):
    a,l,q=m.group(1),int(m.group(2)),m.group(3); n+=1
    if a not in A: print("unknown alias",a); bad+=1; continue
    f=A[a]
    if f not in cache: cache[f]=open(root+f,encoding="utf-8",errors="replace").read().split("\n")
    L=cache[f]
    parts=[p.strip() for p in q.split(" [...] ")]
    line=L[l-1] if l<=len(L) else ""
    ok=all(p in line for p in parts)
    if not ok:
        bad+=1
        w=[i+1 for i,x in enumerate(L) if all(p in x for p in parts)][:5]
        print("BAD",a,l,repr(q[:90]),"found at",w)
# bare refs without quote
for m in re.finditer(r"\[([A-Z0-9]+):(\d+)(?:-(\d+))?\](?! \")",t):
    if m.group(1) in A:
        f=A[m.group(1)]
        if f not in cache: cache[f]=open(root+f,encoding="utf-8",errors="replace").read().split("\n")
        if int(m.group(2))>len(cache[f]): print("RANGE",m.group(0)); bad+=1
print("quotes",n,"bad",bad)
