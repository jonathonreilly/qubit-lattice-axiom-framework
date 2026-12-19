# Float guide only: least singular value of crossing matrices M_e at random Haar links.
import random, math
from itertools import product, permutations
from math import factorial
random.seed(7)
def qm(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def haar():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v)); return tuple(x/n for x in v)
def run(d, trials):
    links={}
    def L(x,mu):
        k=(x,mu)
        if k not in links: links[k]=haar()
        return links[k]
    worst=1e9
    for _ in range(trials):
        links.clear()
        # M_e as 4x4 real matrix: q -> sum pi * Lp q Rp
        mats={}
        for off in product((-1,0,1),repeat=d):
            steps=[(i,s) for i,s in enumerate(off) if s]
            mass=1.0/(3**d*factorial(len(steps)))
            for pre in permutations(steps):
                path=list(pre)+[(0,1)]*3+[(i,-s) for i,s in reversed(pre)]
                pos=[0]*d; left=(1,0,0,0); right=(1,0,0,0); seen=False; tr=None
                for ax,s in path:
                    base=pos.copy()
                    if s<0: base[ax]-=1
                    U=L(tuple(base),ax)
                    if s<0: U=inv(U)
                    if ax==0 and base[0]==1:
                        seen=True; tr=tuple(pos[1:])
                    elif not seen: left=qm(left,U)
                    else: right=qm(right,U)
                    pos[ax]+=s
                M=mats.setdefault(tr,[[0.0]*4 for _ in range(4)])
                for j in range(4):
                    e=[0,0,0,0]; e[j]=1
                    col=qm(qm(left,tuple(e)),right)
                    for i in range(4): M[i][j]+=mass*col[i]
        a=1.0/3**(d-1)
        for tr,M in mats.items():
            if sum(abs(x) for x in tr)!=1: continue
            # least singular value via min over eigen of M^T M by power iteration on inverse? use brute: smallest sv via Jacobi
            A=[[sum(M[k][i]*M[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
            # Jacobi eigenvalues
            for _ in range(60):
                for p in range(4):
                    for q in range(p+1,4):
                        if abs(A[p][q])<1e-15: continue
                        th=0.5*math.atan2(2*A[p][q],A[q][q]-A[p][p])
                        c,s=math.cos(th),math.sin(th)
                        for k in range(4):
                            akp,akq=A[k][p],A[k][q]
                            A[k][p]=c*akp-s*akq; A[k][q]=s*akp+c*akq
                        for k in range(4):
                            apk,aqk=A[p][k],A[q][k]
                            A[p][k]=c*apk-s*aqk; A[q][k]=s*apk+c*aqk
            smin=math.sqrt(max(0,min(A[i][i] for i in range(4))))
            worst=min(worst,smin/a)
    return worst
print('4D worst sigma_min/a', run(4,30))
print('5D worst sigma_min/a (axial on all 4 axes)', run(5,4))
