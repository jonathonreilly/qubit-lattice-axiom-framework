"""Finite arithmetic/linear algebra checks, not proofs of Wilson hypotheses."""
import math
import numpy as np

r = 1-1e-9
P = r*np.eye(8)+(1-r)*np.ones((8,8))/8
assert np.all(P > 0)
assert np.allclose(np.linalg.eigvalsh(P), [r]*7+[1])
# Walsh characters of Z_2^3 on each factor.
chars = np.array([[(-1)**((i&j).bit_count()) for i in range(8)]
                  for j in range(8)])/math.sqrt(8)
for t in (1,4,100):
    Pt = np.linalg.matrix_power(P,t)
    assert abs(chars[0]@Pt@chars[0]-1) < 1e-12
    assert abs(np.trace(Pt)-(1+7*r**t)) < 1e-10
    Q = np.array([np.kron(c,c) for c in chars])
    assert abs(np.trace(Q@np.kron(Pt,Pt)@Q.T)-(1+7*r**(2*t))) < 1e-10
# Scalar pressure coefficient; no positive edge in this control.
bose=math.pi**2/90
assert bose < math.log(8)
for t in (4,16,64):
    k=lambda u:bose/u**3
    assert 0 < k(t)-k(t+1) <= (k(t//2)-k(t))/(t-t//2)
    partial=sum(j**-4 for j in range(1,1000))/math.pi**2/t**3
    assert 0 < k(t)-partial < t**-3/(3*998**3*math.pi**2)
for removed in (0,.1,.4,.99,1):
    assert 2*(1-math.sqrt(1-removed)) <= 2*removed+1e-14
# Arbitrary negative unit tensor when retention is empty is invalid.
psi=np.array([1.,0.])
assert np.linalg.norm(psi-(-psi))**2 > 2
for n in (1000,4000,16000):
    m,u=n//100,n//10
    c=.01
    short=c/m**3
    long=math.log(10)/(n-u)**3
    assert short-long > c/(2*m**3)
    # For the comparison one can always take the long spectator length huge.
    beta=m**(16/7)
    L=math.ceil(384*beta*m**4/c)
    assert 96*beta*m/L <= short/4+1e-18
print("charge, pressure, slope, and normalization controls passed")

# Hermite degree-two Bessel budget (exact Gaussian fourth moments).
for d in (2,3,7,12):
    rng=np.random.default_rng(d)
    A=rng.normal(size=(d,d)); A=(A+A.T)/2
    A=A/np.linalg.norm(A)
    # Wick covariance of Z_i Z_j is delta_ik delta_jl + delta_il delta_jk.
    quad_var=sum(A[i,j]*A[k,l]*((i==k and j==l)+(i==l and j==k))
                 for i in range(d) for j in range(d)
                 for k in range(d) for l in range(d))
    assert abs(quad_var-2)<1e-12
# New exponent window using the sqrt(d) smoothing and Frobenius Hessian.
for alpha in (.01,.05,.07,1/13-1e-5):
    low=2*alpha
    high=min(.5-4*alpha,(1-9*alpha)/2,1-8*alpha)
    eta=(low+high)/2
    assert all(v<0 for v in (6*alpha-2,2*alpha-eta,4*alpha+eta-.5,
                            9*alpha+2*eta-1,8*alpha+eta-1))
print("Hermite matrix and improved Stein exponent controls passed")

# Check ordinal-pair uniqueness for exhaustive small multiaxis paths.
from itertools import permutations
for steps in ([(0,1),(0,2),(1,1),(1,2),(2,1)],
              [(0,1),(1,1),(2,1),(3,1)]):
    for path in set(permutations(steps)):
        if any([q for a,q in path if a==i] != sorted(q for a,q in path if a==i)
               for i in range(4)):
            continue
        arr=list(path); faces=set()
        for stop in range(len(arr)-1,0,-1):
            for p in range(stop):
                if arr[p][0]<=arr[p+1][0]:
                    continue
                a1,q1=arr[p];a2,q2=arr[p+1]
                base=[sum(a==i for a,_ in arr[:p]) for i in range(4)]
                assert base[a1]==q1-1 and base[a2]==q2-1
                face=(a2,a1,tuple(base))
                assert face not in faces
                faces.add(face)
                arr[p],arr[p+1]=arr[p+1],arr[p]
# Exact common-cell seams for a dyadic b^4 block.
for b in (2,4,8,16):
    sum4=sum8=0
    # At side s each axis's seam is at every odd multiple of s/2.
    s=2
    while s<=b:
        count=3*4*(b//s)*b**3  # three colors and four edge axes
        sum4+=count*s**4; sum8+=count*s**8
        s*=2
    assert sum4 <= 16*b**7 and sum8 <= 16*b**11
for alpha in (.01,.05,.08,1/11-1e-5):
    low=2*alpha
    high=min(.5-3.5*alpha,(1-7*alpha)/2,1-5.5*alpha)
    eta=(low+high)/2
    assert all(v<0 for v in (6*alpha-2,2*alpha-eta,3.5*alpha+eta-.5,
                            7*alpha+2*eta-1,5.5*alpha+eta-1))
print("stable-sort face multiplicity, seam sums and refined exponent checks passed")
