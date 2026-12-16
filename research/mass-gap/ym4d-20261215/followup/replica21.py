"""Finite checks of RL21 identities only; no analytic certification."""
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np

# Exact quotient normalization for a toy spatial coboundary with nontrivial flat kernel.
# d: F2^3 -> F2^2, rank 2, flat generator 100.
D = lambda z: z & 3
weight=lambda w,eta:eta**w.bit_count()
eta=F(1,3)
for q in range(8):
    c = lambda z: (-1)**((q&z).bit_count())
    whole=sum(weight(D(z),eta)*c(z)/8 for z in range(8))
    quotient=sum(weight(w,eta)*c(w)/4 for w in range(4)) if not q&4 else 0
    assert whole==quotient

# Nonuniform old-spatial-axis crossing: 2 tangential bits, 1 aux crossing bit, D_i c=(c,c).
# Two sign-quaternion states on each of two crossing links: PSD constant and odd Gram kernels.
# Positive entries K_signed = alpha + sign*beta*x*y; ordinary K=gamma+delta*x*y.
a=[F(1,5), F(2,3)]; alpha,beta=F(3),F(2); gamma,delta=F(5),F(1)
states=list(product(range(4),(-1,1),(-1,1)))
def kr(b,bp,x,y,xp,yp):
    return sum((alpha+(-1)**c*beta*x*xp)*(gamma+delta*y*yp)*a[0]**((b^bp^3*c)&1)*a[1]**(((b^bp^3*c)>>1)&1)/2 for c in (0,1))
K={(b,x,y,bp,xp,yp):kr(b,bp,x,y,xp,yp) for b,x,y in states for bp,xp,yp in states}
for v,vp in product(range(4), repeat=2):
    for x,y,xp,yp in product((-1,1),repeat=4):
        # Fourier transformed operator using uniform probability over second bit slice.
        z=sum((-1)**((v&b).bit_count()+(vp&bp).bit_count())*K[b,x,y,bp,xp,yp]/16 for b,bp in product(range(4),repeat=2))
        p=np.prod([(1+(-1)**((v>>i)&1)*a[i])/2 for i in range(2)])
        target=p*(beta*x*xp if v.bit_count()%2 else alpha)*(gamma+delta*y*yp) if v==vp else 0
        assert z==target
X=np.array([[float(K[b,x,y,bp,xp,yp]) for bp,xp,yp in states] for b,x,y in states]); assert np.linalg.eigvalsh(X).min()>-1e-9

# One-axis marked counts including cube-factor patterns; mutually dependent choices no issue.
P=5
cross_faces=(1,3,0,2,4); tangent_faces=(4,0,0,1,2)
cross_cubes=(2,0,1,0,3); tangent_cubes=(0,3,0,2,1)
for seq,kind in ((cross_faces,'cross'),(tangent_faces,'tangent'),(cross_cubes,'cross'),(tangent_cubes,'tangent')):
    reps=[P*seq[j if kind=='cross' or h==0 else (j+1)%P] for j,h in product(range(P),range(2))]
    assert F(sum(reps),2*P)==sum(seq)

# Local lifted density from a normalized whole-word law. Two disjoint size-four generators.
# This artificial law is only a check of the exact local character and independent-replica identity.
words=[0,15,240,255]; t=F(1,8)
for eta in (F(1,100),F(1,3),F(4,5)):
    raw=[(eta*t)**w.bit_count() for w in words]; norm=sum(raw); p={w:r/norm for w,r in zip(words,raw)}
    pr=lambda s,k:((1-eta)/2)**s.bit_count()*((1+eta)/2)**(k-s.bit_count())
    f=lambda s:sum(p[w]*eta**(-w.bit_count())*(-1)**((s&w).bit_count()) for w in words)
    assert all(f(s)>=0 for s in range(256)); assert sum(pr(s,8)*f(s) for s in range(256))==1
    for R in (1,15,85,255):
        coords=[i for i in range(8) if R>>i&1]; k=len(coords)
        compress=lambda s:sum(((s>>i)&1)<<j for j,i in enumerate(coords))
        marginal={r:sum(pr(s,8)*f(s) for s in range(256) if compress(s)==r)/pr(r,k) for r in range(1<<k)}
        for r,m in marginal.items():
            rs=sum(((r>>j)&1)<<i for j,i in enumerate(coords))
            assert m==sum(p[w]*eta**(-((w&R).bit_count()))*(-1)**((w&rs).bit_count()) for w in words)
        chi2=sum(pr(r,k)*m*m for r,m in marginal.items())-1
        rep=sum(p[w]*p[wp]*eta**(-2*(w&wp&R).bit_count()) for w,wp in product(words,repeat=2))-1
        moments=sum((eta**-2-1)**A.bit_count()*sum(p[w] for w in words if A&w==A)**2 for A in range(1,256) if A&R==A)
        assert chi2==rep==moments
        # Local PSD insertion on word-pair group; bitwise Fourier diagonal nonnegative.
        H={(w,wp):eta**((w&~R).bit_count()+(wp&~R).bit_count()+((w^wp)&R).bit_count()) for w,wp in product(words,repeat=2)}
        for a,b in product((0,1,16,17),repeat=2):
            assert sum(h*(-1)**((a&w).bit_count()+(b&wp).bit_count()) for (w,wp),h in H.items())>=0
        # Simultaneous roots check for this disjoint-loop law, and exact binomial envelope.
        for A in range(1,256):
            assert sum(p[w] for w in words if A&w==A)<=(eta*t)**max(4,A.bit_count())
        envelope=sum(F(len(list(combinations(coords,l))))*(1-eta*eta)**l*eta**(2*(max(4,l)-l))*t**(2*max(4,l)) for l in range(1,k+1))
        assert chi2<=envelope
print('RL21 exact flat projection normalization, nonuniform partial-bit PSD blocks, joint face/cube fold count, local lifted marginal and independent-replica chi-square/PSD insertion: pass')
