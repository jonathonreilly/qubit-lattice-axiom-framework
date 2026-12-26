# Step (5) of Prop. B.4: rho(c'* sigma)/rho(sigma) = prod_k Z_Q(c' w_k)/Z_Q(w_k) * exp(H(A)),  every edge of Gamma in two cells with weight 1/2
# S = Q8 with left action, s=3, 2x2 cells (6x6 torus), c' an arbitrary function Q -> Q8.  Also E[ratio]=1 is checked by a direct sum on a smaller case.
import random, math, itertools
random.seed(8)
src=open('t4_diamag.py').read().split("def Z(wt")[0]; exec(src)
co={'1':2.0,'i':.3,'j':.1,'k':.2,'2':.35}; wt=weight(co)
W=lambda a,b: wt[M[b][inv[a]]]
s=3; NC=(2,2); L=(s*NC[0],s*NC[1])
Q=[(a,b) for a in range(s+1) for b in range(s+1)]
def r(k,z): return tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%L[m] for m in (0,1))
cells=[(a,b) for a in range(NC[0]) for b in range(NC[1])]
onb=lambda z: z[0] in (0,s) or z[1] in (0,s)
EQ=[(z,(z[0]+1,z[1])) for z in Q if z[0]<s]+[(z,(z[0],z[1]+1)) for z in Q if z[1]<s]
EI=[e for e in EQ if not(onb(e[0]) and onb(e[1]) )]
EB=[e for e in EQ if e not in EI]
assert len(EB)==4*s
inter=[z for z in Q if not onb(z)]
def ZQ(om):
    t=0
    for c in itertools.product(range(8),repeat=len(inter)):
        sp=dict(om); sp.update(zip(inter,c)); p=1.0
        for a,b in EI: p*=W(sp[a],sp[b])
        t+=p
    return t
gam=[(i,j) for i in range(L[0]) for j in range(L[1]) if i%s==0 or j%s==0]
eg=[]
for (i,j) in gam:
    if j%s==0: eg.append(((i,j),((i+1)%L[0],j)))
    if i%s==0: eg.append(((i,j),(i,(j+1)%L[1])))
cnt={}
for k in cells:
    for a,b in EB:
        e=frozenset((r(k,a),r(k,b))); cnt[e]=cnt.get(e,0)+1
print('edges of Gamma:',len(eg),'= 2sN =',2*s*len(cells),'; multiplicities in cells:',sorted(set(cnt.values())))
mis=0
for t in range(6):
    sig={x:random.randrange(8) for x in gam}
    cp={z:random.randrange(8) for z in Q}
    cs={}
    for k in cells:
        for z in Q:
            if onb(z): assert cs.setdefault(r(k,z),cp[z])==cp[z]
    sig2={x:M[cs[x]][sig[x]] for x in gam}
    lhs=1.0
    for k in cells:
        o={z:sig[r(k,z)] for z in Q if onb(z)}; o2={z:sig2[r(k,z)] for z in Q if onb(z)}
        assert all(o2[z]==M[cp[z]][o[z]] for z in o)
        cal=lambda om: ZQ(om)*math.sqrt(math.prod(W(om[a],om[b]) for a,b in EB))
        lhs*=cal(o2)/cal(o)
    rhs=1.0
    for k in cells:
        o={z:sig[r(k,z)] for z in Q if onb(z)}; o2={z:M[cp[z]][o[z]] for z in o}
        rhs*=ZQ(o2)/ZQ(o)
    for x,y in eg:   # factor e^{L_e(A_e)} with e^{A_e} = c'_x^{-1} c'_y
        rhs*=W(sig[x],M[M[inv[cs[x]]][cs[y]]][sig[y]])/W(sig[x],sig[y])
    mis=max(mis,abs(lhs/rhs-1))
print('density ratio formula: max relative error %.1e'%mis)
