import itertools, math
import numpy as np
from scipy.special import iv
from scipy.integrate import quad
# Finite strictly positive PSD transfer compression; exact mgf stationary ratio.
T=np.array([[1.,.3,.08],[.3,.8,.1],[.08,.1,.3]])
assert min(np.linalg.eigvalsh(T))>0
# B = state 1, compression removes state 2.
A=T[:2,:2]
r=max(np.linalg.eigvalsh(T)); rg=max(np.linalg.eigvalsh(A))
v=np.linalg.eigh(A)[1][:,-1]; b=v[1]**2
# conditional one-step B probability uniformly bounded given neighbors on actual cycle
p=max(T[i,1]*T[1,j]/(T@T)[i,j] for i,j in itertools.product(range(3),repeat=2))
# Every partial conditional event is bounded by the same all-other sites bound.
assert p<1
paths=list(itertools.product(range(3),repeat=5))
weights=np.array([math.prod(T[x[j],x[(j+1)%5]] for j in range(5)) for x in paths]); weights/=weights.sum()
for mask in range(32):
    S=[j for j in range(5) if mask>>j&1]
    actual=sum(w for x,w in zip(paths,weights) if all(x[j]==1 for j in S))
    assert actual<=p**len(S)+1e-12
for t in [.1,1.,3.]:
    W=np.diag([1,math.exp(t/2)])
    tilted=max(np.linalg.eigvalsh(W@A@W))
    assert t*b <= math.log(tilted/rg)+1e-12
    assert t*b <= (math.log(r/rg)+math.log1p(p*math.expm1(t)))+1e-12
print('RC23 stationary exponential-frequency compression control: pass')
# Construct full 4D faces for n=6, selected links alternately at different spatial positions.
n=6
shift=lambda x,j: tuple((v+(i==j))%n for i,v in enumerate(x))
sel={((j,0,j%2,0),1) for j in range(4)}
for x in itertools.product(range(n),repeat=4):
    for i,j in itertools.combinations(range(4),2):
        es={(x,i),(x,j),(shift(x,i),j),(shift(x,j),i)}
        assert len(es&sel)<=1
print('RC23 alternating spatial edges have no common spacetime plaquette: pass')
# Z(w)=2 I_1(w)/w, removable at zero, compare Haar axial integral.
Z=lambda w: 1. if w==0 else 2*iv(1,w)/w
for beta in (2,4,10):
    for r,s in [(0.,2.),(6.,4.),(4.,6.),(2.,0.)]:
        direct=lambda w: 2/math.pi*quad(lambda t: math.exp(w*math.cos(t))*math.sin(t)**2,0,math.pi,epsabs=1e-12)[0]
        ratio=Z(beta*s)/Z(beta*r)
        assert math.isclose(ratio,direct(beta*s)/direct(beta*r),rel_tol=1e-9)
        assert ratio<=math.exp(2*beta)*(1+1e-12)
print('RC23 exact sign-flip ratio, zero staple and full-support bound: pass')
