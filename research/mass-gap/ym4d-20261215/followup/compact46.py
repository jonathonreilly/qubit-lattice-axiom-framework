"""PC46 finite algebra and adverse, non-Wilson spectral controls."""
from fractions import Fraction as Q
from math import exp, expm1, log


# Perfectly shared labels. Density matrix relative to the product of
# identical marginals, zero off diagonal, diagonal 1/p_i.
for b in (4, 8, 16, 32):
    n=2**b
    p=1/(b*log(2))
    rows=[(1,1-p),(n,p/n)]
    I=sum(k*t*log(1/t) for k,t in rows)
    assert I<2
    assert sum(k for k,t in rows)==n+1
    for M in (2,8,32,1e6):
        tail=sum(k*t*t*max(0,1/t-M) for k,t in rows)
        hs2=sum(k*min(1,M*t)**2 for k,t in rows)
        assert tail<=(I+exp(-1))/log(M)
        assert hs2<=M
    print("rare labels, information and squared density",n,round(I,5),n+1)
# Verify triangle and truncation prices in the squared-distance estimate.
for j in range(1,16):
    eta=Q(1,2**j)
    dist=2*(2*eta**2/16+2*eta**2/16)+4*eta**2/8
    assert dist==eta*eta
# Odd displacements distinguish a spatial sign lost by all even-only tests.
for j in range(1,10):
    assert (1-(-1)**(2*j))**2==0
    assert (1-(-1)**(2*j-1))**2==4
print("net prices and odd-stride control passed")
for b in (6,12,18,24):
    L=2**b
    T=4*log(L)
    p=[-expm1(-T/L**k) for k in (2,3,4)]
    ratios=[L**3*w/T for w in p]
    assert ratios[0]>.99*L
    assert .99<ratios[1]<=1 and ratios[2]<=1/L
    assert L**3*exp(-T)<1
    print("side and cubic threshold ratios",L,*(format(x,'.5g') for x in ratios))
# One hidden state plus a calibrated band of multiplicity L^3.
# Compare the retained powers for hidden short-period deficit L^-3 by
# mere upper bound two. Use rational powers to avoid rounding near two.
for L in (16,32,64):
    z=Q(1,L)
    extra=Q(1,L**3)
    rj=1-extra
    H=lambda power:1+rj+(L**3-1)*z**power
    assert H(5)>2 and H(7)<2
    for power in (5,6,7):
        assert 2-H(power)+(L**3-1)*z**power==1-rj
print("one removed eigenvector, multiplicity gain and missed regime passed")
