# c_1/T at N/2 for many shapes (all space sides >= 2), both kinds of twist
import itertools, sys, time
from fastc1 import Fast
from Tgen import Tgen
out=open('scan_fast.txt','a'); n=0; mn={}; t0=time.time()
Ls=(2,3,4,5,6,8,10); Ns=(3,5,7,9,13,17,25)
jobs=[]
for tw in ('3','1'):
    for L in itertools.product(Ls,repeat=3):
        if tw=='3' and not (L[0]<=L[1]<=L[2]): continue
        if tw=='1' and not (L[0]<=L[1]): continue
        for N in Ns:
            V=N*L[0]*L[1]*L[2]
            if V<=6000: jobs.append((V,N,L,tw))
jobs.sort(key=lambda j:j[0]); print(len(jobs),'boxes',flush=True)
for V,N,L,tw in jobs:
    c=Fast(N,L,tw).c1(); T=Tgen(N,L,tw)[0]; r=c/T; n+=1
    out.write('%d %d %d %d tw%s c1=%.8g T=%.8g r=%.5f\n'%(N,*L,tw,c,T,r)); out.flush()
    if r<=min(mn.values(),default=9): mn[(N,L,tw)]=r; print('new minimum %.5f at'%r,N,L,tw,flush=True)
    if n%200==0: print(n,'done, V =',V,'%.0f s'%(time.time()-t0),flush=True)
print('all done',n,'%.0f s'%(time.time()-t0))
