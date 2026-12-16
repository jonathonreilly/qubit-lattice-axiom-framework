"""Finite exact and numerical controls for BL27Q, not proof verification."""
from fractions import Fraction as F
from itertools import product
from math import log
import numpy as np

# A common exterior with unequal weights and varying conditional coordinate
# biases. Exact arithmetic tests the actual marginal, not Haar substitution.
pi=[F(1,7),F(2,7),F(4,7)]
biases=[[F(1,10),F(-1,6),F(1,8)],
        [F(-1,10),F(1,6),F(0)],
        [F(1,20),F(1,12),F(-1,8)]]
r=len(biases[0]); ys=list(product((-1,1), repeat=r))
p=[[np.prod([(1+b*y)/2 for b,y in zip(bs,yy)]) for yy in ys] for bs in biases]
assert all(sum(pe)==1 for pe in p)
pb=[sum(w*pe[i] for w,pe in zip(pi,p)) for i in range(len(ys))]
d=[max(abs(bs[j]) for bs in biases) for j in range(r)]
v=[4*u*u/(1-u) for u in d]
V=np.prod([1+t for t in v])-1
chi=lambda a,b: sum((x-y)**2/y for x,y in zip(a,b))
pair=max(chi(a,b) for a in p for b in p)
joint=sum(w*chi(pe,pb) for w,pe in zip(pi,p))
assert joint<=pair<=V
kl=lambda a,b:sum(float(x)*log(float(x/y)) for x,y in zip(a,b))
forward=sum(float(w)*kl(pe,pb) for w,pe in zip(pi,p))
reverse=sum(float(w)*kl(pb,pe) for w,pe in zip(pi,p))
assert 0<=forward<=float(sum(v))
assert 0<=reverse<=float(sum(v))
for index in range(len(ys)):
    f=[F(1) if i==index else F(0) for i in range(len(ys))]
    mean=sum(x*y for x,y in zip(f,pb))
    var=sum((x-mean)**2*y for x,y in zip(f,pb))
    cond_means=[sum((x-mean)*y for x,y in zip(f,pe)) for pe in p]
    pred=sum(w*x*x for w,x in zip(pi,cond_means))
    assert pred<=V*var
q=[F(1,2**r)]*2**r
assert all(chi(pe,q)<=np.prod([1+t*t for t in d])-1 for pe in p)
print(f"Actual-marginal chi²={float(joint):.9f}, pair upper={float(pair):.9f}, bound={float(V):.9f}")
print(f"Forward KL={forward:.9f}; reverse KL={reverse:.9f}; additive upper={float(sum(v)):.9f}")
print("Exact normalized arbitrary single rare-label readouts and Haar comparison passed")

# Common hidden bit, independent conditional samples: near perfect recovery
# once r eps² is large, even though each marginal bias is tiny.
for r,eps in [(1000000,1e-4),(1000000,0.03)]:
    signal=r*eps*eps
    corr2=signal/(1-eps*eps+signal)
    print(f"Common-bit r={r}, eps={eps:.4g}, r eps²={signal:.6g}, linear squared correlation={corr2:.9f}")
    if signal<.1:
        assert corr2<.1
        assert r*eps>10 # joint relative sup cost already unhelpful
    else: assert corr2>.99
D=.6;K=1.5  # strictly between 2D and 4D
assert 2*D<K<4*D
for beta in [100,200,400]:
    b=int(K*beta**2)
    logx=-(b-2)*log(1+1/(4*beta))
    logr=log(4)+D*beta
    assert logr+2*logx<0<logr+logx
    print(f"beta={beta}: joint sup log cost={logr+logx:.6f}; square log cost={logr+2*logx:.6f}")
print("BL27Q finite diagnostics: PASS (not a proof verification)")
