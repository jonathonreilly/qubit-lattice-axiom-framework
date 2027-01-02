# check that every *.md file named in the drafts exists ; print candidates for those that do not
import re,os,sys,glob
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-a/"
T=B+"_astra-thread/research/mass-gap/ym4d-20261215/"; L=B+"_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/"
allf={}
for root in (T,L,B+"record",B+"work"):
    for d,_,fs in os.walk(root):
        for f in fs:
            if f.endswith(('.md','.txt')): allf.setdefault(f,[]).append(d.replace(B,''))
for fn in ('data1.py','data2.py','rest.md','sum12.md','head.md'):
    s=open(B+'work/sweepH/'+fn).read()
    for m in sorted(set(re.findall(r'[A-Za-z0-9_\-]+\.(?:md|txt)',s))):
        if m not in allf: print(fn,'MISSING',m)
