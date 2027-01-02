"""Numerical stress test for floating point candidates; cannot certify anything."""
from cthigher import *
import sys
def skel(n,acap):
    o=object.__new__(Higher);o.n=n
    tags=[]
    for l in range(min(n,acap)+1):
        ts0,B=angbase(l)
        if l==0:ts0.insert(0,(0,0,0,0,0,0))
        tags.extend((l,*tag) for tag in ts0)
    o.tags=tags;o.H=len(tags)
    o.levels=np.array([k[0] for k in tags])
    return o
def verify(o,F,tlim=50,show=True):
    n=o.n;bad=[]
    for t in list(range(tlim+1))+[100,101,1000,1001,100000,100001]:
        for d in range(min(t,4)+1):
            red=o.reduction(t,d)
            if red is None:continue
            l,a,fac,ii=red
            D=np.zeros((l,l,n+1))
            np.add.at(D,(a[:,0],a[:,1]),fac[:,None]*F[:,ii].T)
            k,j=np.triu_indices(l)
            D[j,k]=D[k,j]
            # Grid uniform in (e−t−1)/(e+7)
            f=np.linspace(0,1,151)
            inv=(1-f)/(t+8)
            p=np.arange(n+1)
            u=(1-7*inv[:,None])**p*inv[:,None]**(n-p)*7.**n
            W=(u@D.reshape(-1,n+1).T).reshape(-1,l,l)
            e=np.linalg.eigvalsh(W)
            w=e[:,0].argmin()
            E=1/inv[w]-7 if inv[w]>0 else np.inf
            bad.append((round(float(e[w,0]),6),t,d,round(E,3)))
    if show:
        for a,b in [(0,8),(9,tlim),(tlim+1,200000)]:
            w=[s for s in bad if a<=s[1]<=b]
            print('spins',a,b,'violations',sum(s[0]<=0. for s in w),'of',len(w),'worst',sorted(w)[:6])
        print('vacuum',F[0,0])
    return bad
if __name__=='__main__':
    o=skel(*map(int,sys.argv[1:3]))
    F=np.load(str(__file__)[:-11]+sys.argv[3]+'.npy')
    verify(o,F)
