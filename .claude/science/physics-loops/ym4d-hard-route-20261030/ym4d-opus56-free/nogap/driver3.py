# more statistics for SU(2), r = 6, where p rises; writes scratch/pdata_extra.txt (same columns as pdata.txt); resumable
import subprocess,os
OUT='scratch/pdata_extra.txt'
jobs=[(2,6,b,30000,1000,s) for s in (1,2) for b in (2.45,2.5,2.4,2.55,2.35,2.6,2.3)]
n=0
if os.path.exists(OUT): n=sum(1 for l in open(OUT) if len(l.split())==7)
for k,(G,r,b,nm,nt,s) in enumerate(jobs):
    if k<n: continue
    res=[]
    for box,T in ((0,r),(1,2*r)):
        res+=subprocess.run(['nice','-n','15','./scratch/mc',str(G),str(T),str(2*r),str(b),str(nt),str(nm),'1',str(900001+1000*k+17*box)],capture_output=True,text=True).stdout.split()
    if len(res)==4:
        with open(OUT,'a') as f: f.write(' '.join([str(G),str(r),str(b)]+res)+'\n')
