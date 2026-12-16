"""KT27 finite checks: true SU2 spectral attenuation and crossed marked matrices."""
import itertools as it
import math
import numpy as np
from scipy.special import ive

# True SU2 character eigenvalues with stable exponentially scaled Bessel functions.
count = 0
for beta in [.2, 1., 2., 5., 12., 50., 200.]:
    ell = np.arange(1, 42)
    lam = 2*ive(ell,beta)/beta
    assert np.all(lam>0)
    for q in [.125,.3,.5,.9,.99,1.]:
        small=2*ive(ell,q*beta)/(q*beta)
        scalar=small[0]/lam[0]
        assert np.all(small/lam<=scalar*(1+2e-12))
        assert scalar<=q**(-1.5)*(1+2e-12)
        count+=len(ell)
print(f"SU2 Bessel eigenvalue comparisons: {count} samples; probability-Haar scalar ratio bounded by q^(-3/2)")

# Finite node positive cubature control: actual quaternion zonal kernels evaluated at
# arbitrary nodes. Abstract one-bit toy with crossover word d=b+b'+c, not full 4D gauge projection.
rng=np.random.default_rng(27)
n=18
nodes=rng.normal(size=(n,4)); nodes/=np.linalg.norm(nodes,axis=1)[:,None]
w=rng.random(n); w/=w.sum()
dot=np.clip(nodes@nodes.T,-1,1)
bits=np.array(list(it.product([0,1],repeat=2)))
beta=9.; q=.5; eta=.7; theta=1-q
D=2*n
M=np.exp(rng.uniform(-3,2,size=D)); G=np.tile(np.arange(n)%5!=0,2)
diag=np.sqrt(M)*G
sqrtw=np.sqrt(np.tile(w,2)/2)
R=np.sqrt(np.outer(np.tile(w,2)/2,np.tile(w,2)/2))
def crossing(t,eta,word=None,hmin=None):
    mat=np.zeros((D,D))
    for b,bp in bits:
        block=np.zeros((n,n))
        for c in [0,1]:
            d=(b+bp+c)%2
            if word is not None and d!=word: continue
            h=1-(-1)**c*dot
            v=np.exp(-t*h)*eta**d/2
            if hmin is not None: v*=h>=hmin
            block+=v
        mat[b*n:(b+1)*n,bp*n:(bp+1)*n]=block
    return R*mat

C=crossing(beta,eta)
Cq=crossing(q*beta,eta)
A=q**(-1.5)
assert np.linalg.eigvalsh(C).min()>-1e-11
assert np.linalg.eigvalsh(Cq).min()>-1e-11
assert np.linalg.eigvalsh(A*C-Cq).min()>-1e-11
B=diag[:,None]*C*diag
Bq=diag[:,None]*Cq*diag
Hq=diag[:,None]*crossing(q*beta,eta,word=1)*diag
A0=diag[:,None]*crossing(beta,eta,word=0)*diag
A0q=diag[:,None]*crossing(q*beta,eta,word=0)*diag
assert np.linalg.eigvalsh(A*A0-A0q).min()>-1e-11
assert np.linalg.eigvalsh(A*B-Bq).min()>-1e-11
assert np.linalg.norm(Hq,2)<=eta*A*np.linalg.norm(B,2)*(1+1e-12)
# One word translation in the bit label with no extra scalar.
U=np.roll(np.eye(D),n,axis=0)
assert np.allclose(crossing(q*beta,eta,word=1), eta*crossing(q*beta,eta,word=0)@U)
# Arbitrary noncommuting multiplications, mixed regular and marked steps.
for P in [4,5,8]:
    base=np.trace(np.linalg.matrix_power(B,P))
    actual=np.trace(Bq@B@Hq@np.linalg.matrix_power(B,P-3))/base
    assert actual>=0 and actual<=eta*A*A *(1+1e-11)
    actual_all=np.trace(np.linalg.matrix_power(Bq,P))/base
    assert actual_all>0 and actual_all<=A**P*(1+1e-11)
# Actual nonnegative hidden face action threshold, one marked bad word.
s=.8
L=diag[:,None]*crossing(beta,eta,word=1,hmin=s)*diag
bound=eta*A*math.exp(-theta*beta*s)
assert np.all(L<=math.exp(-theta*beta*s)*Hq+1e-15)
assert np.linalg.norm(L,2)<=bound*np.linalg.norm(B,2)*(1+1e-11)
print("finite SU2-node crossed word PSD attenuation, actual normalized mixed mark traces and threshold norms: PASS")

# Endpoint weights are neither dropped nor commuted; the exact normalized B differs
# from Bq even when compressed to the same coordinate support.
assert np.linalg.norm(B@Bq-Bq@B)>1e-8
# Check a spatial-multiplier shortcut really can violate the universal bound.
s=.5
for b in [10.,20.,40.]:
    assert math.exp(theta*b*s)>A
print("noncommuting spatial multipliers and false spatial-attenuation shortcut controls: PASS")

# Spatial weak-rich static Wilson record: commuting U_2=exp(i (-1)^x1 alpha/2).
# Use oriented abelian link angles, with 0 the time axis.
L0=6; alpha=1.4; t=.9
assert 0<math.cos(alpha)<t<1
all_sites=list(it.product(range(L0),repeat=4))
def sh(x,i): return tuple((v+(j==i))%L0 for j,v in enumerate(x))
def angle(x,i): return (-1)**x[1]*alpha/2 if i==2 else 0.
weak=0
for x in all_sites:
    for i,j in it.combinations(range(4),2):
        F=angle(x,i)+angle(sh(x,i),j)-angle(sh(x,j),i)-angle(x,j)
        assert math.cos(F)>0 # preferred word zero, untied decoder zero.
        if (i,j)==(1,2):
            assert abs(abs(F)-alpha)<1e-13 and math.cos(F)<t
            weak+=1
        else: assert F==0
assert weak==L0**4
print(f"static true periodic abelian decoded-zero field: {weak} spatial-weak faces, zero mixed curvature")

# Two-cap slow construction exponent and independent gapless factor.
delta=.25; d=.8; c=1+math.cos(2*delta)
assert 0<d<c
for beta in [40.,80.,120.]:
    physical=beta**1.5*math.exp(-(c-d)*beta)
    assert physical<1e-12
for n in [100,1000,10000]:
    heat=1/(-math.expm1(-1/n))
    assert heat>=n
print("antipodal-cap tunneling exponent and massless independent oscillator controls: PASS")
