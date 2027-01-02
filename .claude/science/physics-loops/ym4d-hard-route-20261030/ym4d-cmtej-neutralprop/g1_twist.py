# G1: finite twist algebra (guide; the same facts are kernel-checked in R2281.lean)
from fractions import Fraction as F
from itertools import product
planes=[(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]
def pf(n): # n tuple of 6 bits in plane order
    return (n[0]*n[5]+n[1]*n[4]+n[2]*n[3])%2
comp={0:5,5:0,1:4,4:1,2:3,3:2}
allN=list(product([0,1],repeat=6))
print("Pf=0:",sum(1 for n in allN if pf(n)==0),"Pf=1:",sum(1 for n in allN if pf(n)==1))
K={mu:[i for i,p in enumerate(planes) if mu in p] for mu in (1,2,3,4)}
def inK(n,mu): return all(n[i]==0 for i in range(6) if i not in K[mu])
union=[n for n in allN if any(inK(n,mu) for mu in (1,2,3,4))]
print("|union K_mu| =",len(union))
weights={
 'per':lambda n: F(1) if sum(n)==0 else F(0),
 'full':lambda n: F(1,8),
 'kappa':lambda n: F(1,8)*(-1)**pf(n),
 'neutral0':lambda n: F(1,8) if inK(n,4) else F(0),
}
ok=True
for name,w in weights.items():
    vals=set(); onecount=set()
    for mu in (1,2,3,4):
        Km=K[mu]; Mm=[i for i in range(6) if i not in Km]
        for mbits in product([0,1],repeat=3):
            for ebits in product([0,1],repeat=3):
                q=F(0)
                for kbits in product([0,1],repeat=3):
                    n=[0]*6
                    for i,b in zip(Mm,mbits): n[i]=b
                    for i,b in zip(Km,kbits): n[i]=b
                    sign=(-1)**(sum(a*b for a,b in zip(ebits,kbits))%2)
                    q+=w(tuple(n))*sign
                vals.add((mu,q))
                if name=='kappa' and q==1:
                    # expected: e_p = m_{comp(p)}
                    md={i:b for i,b in zip(Mm,mbits)}
                    exp=tuple(md[comp[i]] for i in Km)
                    if exp!=ebits: ok=False; print("kappa e mismatch",mu,mbits,ebits)
            if name=='kappa':
                cnt=0
                for ebits in product([0,1],repeat=3):
                    q=sum(w(tuple(( {i:b for i,b in zip(Mm,mbits)}|{i:b for i,b in zip(Km,kb)} )[j] for j in range(6)))*(-1)**(sum(a*b for a,b in zip(ebits,kb))%2) for kb in product([0,1],repeat=3))
                    cnt+= (q==1)
                onecount.add(cnt)
    byframe={}
    for mu,q in vals: byframe.setdefault(mu,set()).add(q)
    print(name,{mu:sorted(str(x) for x in s) for mu,s in sorted(byframe.items())}, "ones per (mu,m):" ,onecount if name=='kappa' else '')
print("kappa e = dual(m) check:", ok)
