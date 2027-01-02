# second scan plan; skips finished points; usage: python3 scratch/driver2.py
import subprocess,os
OUT='scratch/pdata.txt'
def fr(a,b,h):
    n=int(round((b-a)/h)); return [round(a+i*h,4) for i in range(n+1)]
jobs=[]
def scan(G,r,betas,nm,nt): jobs.extend((G,r,b,nm,nt) for b in betas)
scan(1,4,[1.0125,.98,.995,1.005,1.01,1.0175,.9925],20000,3000)
scan(2,2,fr(1.0,3.2,.1),60000,1000)
scan(2,4,fr(1.9,2.9,.05),30000,1000)
scan(2,3,fr(1.6,3.0,.1)+fr(1.95,2.45,.1),40000,1000)
scan(2,6,fr(2.15,2.65,.05),12000,1000)
scan(2,8,fr(2.3,2.65,.05),8000,1000)
done=set()
for l in open(OUT):
    w=l.split()
    if len(w)==7: done.add((int(w[0]),int(w[1]),float(w[2])))
for k,(G,r,b,nm,nt) in enumerate(jobs):
    if (G,r,b) in done: continue
    res=[]
    for box,T in ((0,r),(1,2*r)):
        res+=subprocess.run(['nice','-n','15','./scratch/mc',str(G),str(T),str(2*r),str(b),str(nt),str(nm),'1',str(5000+1000*k+17*box)],capture_output=True,text=True).stdout.split()
    if len(res)==4:
        with open(OUT,'a') as f: f.write(' '.join([str(G),str(r),str(b)]+res)+'\n')
