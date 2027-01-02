# Claim of attack.md 7c: if F = sum_e f(e) Z^e has nonnegative sector coefficients in all four time frames, then |f(e)| <= f(0).
# LP: maximise +-f(e) subject to f(0) = 1 and sum_k (-1)^{k.chi} f(k,B) >= 0 for every frame i, every chi, B.   (f real on F_2^6)
import itertools, numpy as np
from scipy.optimize import linprog
planes=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; pid={p:i for i,p in enumerate(planes)}
def P(a,b): return pid[(min(a,b),max(a,b))]
E=list(itertools.product((0,1),repeat=6)); idx={e:i for i,e in enumerate(E)}
rows=[]
for i in range(4):
    sp=[a for a in range(4) if a!=i]
    for chi in itertools.product((0,1),repeat=3):
        for B in itertools.product((0,1),repeat=3):
            r=np.zeros(64)
            for k in itertools.product((0,1),repeat=3):
                e=[0]*6
                for n,a in enumerate(sp):
                    e[P(i,a)]=k[n]
                    b,c=[x for x in sp if x!=a]; e[P(b,c)]=B[n]
                r[idx[tuple(e)]]+=(-1)**(sum(x*y for x,y in zip(k,chi)))
            rows.append(r)
A=np.array(rows); print("constraints",A.shape,"rank",np.linalg.matrix_rank(A))
Aeq=np.zeros((1,64)); Aeq[0,idx[(0,)*6]]=1
mx=0
for e in E:
    for s in (1,-1):
        c=np.zeros(64); c[idx[e]]=-s
        res=linprog(c,A_ub=-A,b_ub=np.zeros(len(A)),A_eq=Aeq,b_eq=[1],bounds=[(None,None)]*64,method='highs')
        assert res.status==0,(e,s,res.message); mx=max(mx,-res.fun) if any(e) else mx
print("max over e != 0 and signs of |f(e)| with f(0)=1: %.12f"%mx)
# Theta: f = (-1)^Pf / 8 is feasible, and in every frame its coefficients are 1 for chi = B and 0 otherwise
f=np.array([(-1)**((e[0]*e[5]+e[1]*e[4]+e[2]*e[3])%2)/8 for e in E]); v=A@f
print("Theta: coefficients take the values",sorted(set(np.round(v,12))),", number of ones per frame:",[int(round(v[64*i:64*i+64].sum())) for i in range(4)])
# feasibility without the untwisted box: f(0) = 0 forces f = 0
c=-np.ones(64); Aeq0=Aeq.copy()
res=linprog(np.zeros(64),A_ub=-A,b_ub=np.zeros(len(A)),A_eq=np.vstack([Aeq0,np.ones((1,64))]),b_eq=[0,1],bounds=[(None,None)]*64,method='highs')
print("feasible with f(0)=0 and sum f = 1:",res.status==0)
