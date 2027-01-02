# usage: c.py [-w N] file:a-b[,c-d] ...   prints cited lines (aliases MT FB FA CK2467 etc.)
import sys,os
al={'MT':'record/ym4d-method-transfer-astra63/transfer.md','FB':'record/ym4d-fresh-attack-b-astra63/build.md','FA':'record/ym4d-fresh-attack-astra63/build.md',
'MTB':'record/ym4d-method-transfer-1214-astra63/transfer.md','LC':'record/ym4d-link-cov-astra63/solution.md','TS1':'record/ym4d-two-slab-astra63/solution.md','TS2':'record/ym4d-two-slab-b-astra63/solution.md','CA':'record/ym4d-cube-attack-astra63/solution.md',
'CPMT':'record/ym4d-method-transfer-astra63/CHECKPOINT.md','CPFB':'record/ym4d-fresh-attack-b-astra63/CHECKPOINT.md','CPFA':'record/ym4d-fresh-attack-astra63/CHECKPOINT.md',
'CPMTB':'record/ym4d-method-transfer-1214-astra63/CHECKPOINT.md','CPLC':'record/ym4d-link-cov-astra63/CHECKPOINT.md','CPTS1':'record/ym4d-two-slab-astra63/CHECKPOINT.md','CPTS2':'record/ym4d-two-slab-b-astra63/CHECKPOINT.md','CPCA':'record/ym4d-cube-attack-astra63/CHECKPOINT.md','CPLR':'record/ym4d-lean-replay-astra63/CHECKPOINT.md','PATCH':'record/ym4d-lean-replay-astra63/draft-proposed.patch',
'FIN':'record/FINISH.md'}
R='_releases/OpenAI-YM-20261104/lean/'
T='_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/'
al.update({'TG':T+'GOAL.md','TP':T+'parts/gap.md','TS':T+'parts/gap--slow-sectors.md'})
w=700
a=sys.argv[1:]
if a and a[0]=='-w': w=int(a[1]); a=a[2:]
cache={}
for x in a:
    f,_,r=x.rpartition(':')
    cands=[al.get(f,f),'record/library/'+f,'record/'+f,'work/'+f,R+f,T+f,'_astra-thread/research/mass-gap/ym4d-20261215/'+f]
    p=next((c for c in cands if os.path.isfile(c)),None)
    if not p: print('### NO FILE',f); continue
    if p not in cache: cache[p]=open(p,encoding='utf-8',errors='replace').read().split('\n')
    L=cache[p]
    for part in r.split(','):
        s,_,e=part.partition('-'); s=int(s); e=int(e) if e else s
        print('### %s:%s  (%d lines)'%(p,part,len(L)))
        for n in range(s,min(e,len(L))+1):
            t=L[n-1]
            print('%d| %s%s'%(n,t[:w],' ...[%d]'%len(t) if len(t)>w else ''))
