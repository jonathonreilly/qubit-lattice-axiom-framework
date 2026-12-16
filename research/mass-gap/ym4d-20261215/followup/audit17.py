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
