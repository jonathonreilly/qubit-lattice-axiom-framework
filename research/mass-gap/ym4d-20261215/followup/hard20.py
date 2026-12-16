"""Finite exact and numerical diagnostics; no actual Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import log,sqrt
from collections import defaultdict
import numpy as np
bits=range(8); fbits=range(64)
def dot(a,b):return (a&b).bit_count()%2
# Small linear complex with two copies of each face coordinate; exact code min weight 4.
def d(z):
    b=dot(z,3)|(dot(z,6)<<1)|(dot(z,5)<<2)
    return b|(b<<3)
def dt(s):return sum((dot(s,d(1<<i))<<i) for i in range(3))
Q=sorted(set(dt(s) for s in fbits)); B=sorted(set(d(z) for z in bits))
reps={d(z):z for z in bits}
assert len(Q)==len(B)==4 and min(b.bit_count() for b in B if b)==4
delta=F(1,10000)
nu={q:(1-delta)/len(Q)+(delta if q==0 else 0) for q in Q}
ft={w:sum(p*(-1)**dot(reps[w],q) for q,p in nu.items()) for w in B}
parseval=sum(x*x for x in ft.values())
assert parseval==len(Q)*sum(p*p for p in nu.values())
t=F(1,10)
assert all(abs(m)<=t**w.bit_count() for w,m in ft.items())
KL=sum(float(p)*log(float(p)*len(Q)) for q,p in nu.items())
assert KL<=log(float(parseval))+1e-12
fiber=len(fbits)//len(Q)
lift={s:nu[dt(s)]/fiber for s in fbits}
KLlift=sum(float(p)*log(float(p)*len(fbits)) for s,p in lift.items())
assert abs(KL-KLlift)<1e-12
# Exact sequential Bernoulli transport construction, with coupling to fresh fair bits.
joint={(0,0):F(1)}
for i in range(6):
    mass=defaultdict(F); ones=defaultdict(F); mask=(1<<i)-1
    for s,p in lift.items():
        mass[s&mask]+=p
        if (s>>i)&1: ones[s&mask]+=p
    new=defaultdict(F)
    for (a,b),w in joint.items():
        p=ones[a]/mass[a]
        cases={(1,1):min(p,F(1,2)),(0,0):min(1-p,F(1,2)),(1,0):max(0,p-F(1,2)),(0,1):max(0,F(1,2)-p)}
        for (v,z),x in cases.items():
            if x:new[a|(v<<i),b|(z<<i)]+=w*x
    joint=new
marg=defaultdict(F); marg2=defaultdict(F)
for (a,b),p in joint.items():marg[a]+=p; marg2[b]+=p
assert marg==lift and all(marg2[s]==F(1,64) for s in fbits)
cost=sum(p*(a^b).bit_count() for (a,b),p in joint.items())
edgecost=sum(p*(dt(a)^dt(b)).bit_count() for (a,b),p in joint.items())
assert float(cost)<=sqrt(6*max(0,KL)/2)+1e-10 and edgecost<=4*cost
print("HE20.2-3 exact Parseval, lift entropy and sequential coupling marginals: pass")

# Positive two-coset toy transfer with genuine noncommuting spatial half weights.
chars=np.array([[(-1)**dot(q,z) for z in bits] for q in Q],float)/sqrt(8)
kin=np.array([1.,.31,.37,.43])
C=chars.T@np.diag(kin)@chars
# Ensure C has nonnegative entries (kernel check, not assumed).
assert np.min(C)>0
m=np.array([1+.25*d(z).bit_count()+.04*(d(z)%3) for z in bits])
W=np.diag(np.sqrt(m))
T=W@C@W
lmb,vec=np.linalg.eigh(T)
V=np.diag(np.sqrt(kin))@chars@W
j=len(lmb)-1
nu0=np.abs(V@vec[:,j])**2/lmb[j]
u=4
nuU=np.zeros(len(Q))
for i,x in enumerate(lmb):
    if x<1e-13:continue
    nuU+=x**(u-1)*np.abs(V@vec[:,i])**2/sum(lmb**u)
# Toy's all nonzero d z have weight 4, coefficient computed from exact signed enumerator.
coef=np.array([sum((-1)**dot(q,reps[w]) - 1 for w in B if w) for q in Q],float)
pred=u*np.dot(coef,nuU-nu0)
M=lambda eigs:sum((eigs/max(eigs))**u)
baseline=log(M(lmb))
eta=.04
R=np.array([float(sum(F(4,100)**w.bit_count()*(-1)**dot(q,reps[w]) for w in B)/sum(F(4,100)**w.bit_count() for w in B)) for q in Q])
A=V.T@np.diag(R)@V
actual=(log(M(np.linalg.eigvalsh(A)))-baseline)/eta**4
assert abs(actual-pred)<1e-4, (actual,pred)
# Rank-two concentration control violates hard-end Fourier suppression at local shifts.
qstar=Q[1]
bad={q:F(1,2) if q in (0,qstar) else F(0) for q in Q}
assert any(sum(p*(-1)**dot(q,reps[w]) for q,p in bad.items())>t**w.bit_count() for w in B if w)
print("HE20.4 actual toy top derivative and non-suppressed-character control: pass")
