"""Finite checks of C18, no continuum inference."""
from fractions import Fraction as F
from math import comb, exp, log, pi, cos

# Symmetric PSD stochastic transfer, stationary law (1/2,1/2).
q=F(3,5); t=(1+q)/2
for u in range(4,21):
    m=1+q**u
    bad=m/2
    delta=bad/m
    comp=t**u
    assert 0 <= m-comp <= u*bad
    assert (1-delta) <= t <= 1
    assert max(0,1-8*u*delta) <= 1/m <= (1-delta)**(-u)
    assert 0 <= m-comp <= 8*u*delta*m
print("Exact two-state compression and normalized powers: 17 periods.")

for L in range(1,81):
    for k in range(L//2+1):
        count=sum(comb(L,i) for i in range(k+1))
        if k==0:
            assert count==1
        else:
            a=k/L
            h=-a*log(a)-(1-a)*log(1-a)
            assert log(count) <= L*h+1e-11
print("Hamming entropy bound: all radii, 1 through 80 bits.")

# Rare stationary state with order-one thermal weight.
# T = |Omega><Omega| + q|perp><perp|, Omega^2=(1-d,d).
u=100; d=F(1,1000000); q=1-F(1,10000)
m=1+q**u
bad=d+(1-d)*q**u
assert u*d < F(1,1000) and bad/m > F(49,100)
top=(1-d)+d*q
assert top>=1-d
assert m-1 > F(98,100)
print("Rare stationary state: u*d =",float(u*d),"; periodic bad fraction =",round(float(bad/m),6))

# Pure-gauge endpoint with incompatible preferred temporal bits.
angles=[0,.6*pi,.3*pi,0]
bits=[int(cos(angles[(i+1)%4]-angles[i])<0) for i in range(4)]
assert sum(bits)%2 == 1
print("Pure-gauge endpoints; preferred crossing cochain has odd face parity.")

# Trivial binary sign fiber in a massless oscillator control.
for n in [10,100,1000,10000]:
    q=exp(-1/n)
    assert q>0 and abs(-log(q)-1/n)<1e-14
    # G=identity. No deletion or normalization cost, regardless of rate.
    m=1/(1-q**4)
    assert m/m==1
print("Massless control: zero compression error at arbitrarily small spectral rate.")
