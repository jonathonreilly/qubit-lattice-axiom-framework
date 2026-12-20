"""OM114. Enumerate a periodic reversible chain independently of powers."""
from fractions import Fraction as Q
from itertools import product
from math import log, sqrt, prod


def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))
                       for c in zip(*b)) for r in a)


def check(T, d, K):
    n = T//2
    ab = list(product(range(2),repeat=2))
    triple = list(product(range(2),repeat=3))
    power = [((1,0),(0,1))]
    for _ in range(T):
        power.append(mul(power[-1],K))
    # K is a nonsymmetric stationary transition. Conjugate to a symmetric
    # matrix only when comparing the conditional square roots.
    pi = [K[1][0]/(K[1][0]+K[0][1]),K[0][1]/(K[1][0]+K[0][1])]
    Z = sum(power[T][x][x] for x in range(2))
    pairs = [{k:Q(0) for k in ab} for _ in range(T+1)]
    J = {k:Q(0) for k in triple}
    for w in product(range(2),repeat=T):
        p = prod(K[w[i-1]][w[i]] for i in range(T))/Z
        J[w[0],w[2],w[n+1]] += p
        for h in range(T+1):
            pairs[h][w[0],w[h%T]] += p
    px = [pairs[0][a,a] for a in range(2)]
    assert sum(px)==1 and all(px[x]>=pi[x]/Z for x in range(2))
    def ell(h):
        return sum(float(v)*log(power[h][x][y]/pi[y])
                   for (x,y),v in pairs[h].items())
    e = [ell(T-j)-ell(T) for j in range(T)]
    I = sum(float(v)*log(v/(px[x]*px[y]))
            for (x,y),v in pairs[d].items())
    assert abs(I-log(Z)-e[d]-e[T-d])<2e-13
    assert all(e[j]>=-2e-13 and e[j+1]+e[j-1]>=2*e[j]-2e-13
               for j in range(1,T-1))
    D = sum(float(p)*log(p*px[y]/(pairs[2][x,y]*pairs[n-1][y,z]))
            for (x,y,z),p in J.items())
    assert abs(D-e[n+1]+e[n-1]+e[2])<2e-13 and D<=16*I/T+1.e-13
    w = {(x,z):sqrt(pairs[n-1][x,z]/px[x]) for x,z in ab}
    assert all(pairs[n+1][x,z]==pairs[n-1][x,z] for x,z in ab)
    assert any(pairs[n][x,z]!=pairs[n-1][x,z] for x,z in ab)
    var = 1-sum(sum(float(px[x])*w[x,z] for x in range(2))**2
                for z in range(2))
    assert var>=1-1/float(Z)-1.e-13
    diff = [sum(float(p)*sum((w[x,z]-w[y,z])**2 for z in range(2))
                for (x,y),p in pairs[h].items()) for h in range(T)]
    assert all(diff[h]<=2*h*D+2e-13 for h in range(2,T,2))
    # A tilt of the path starts at pi, not the thermal diagonal.
    epath = sum(float(v)*log(power[T-d][y][x]/power[T][x][x])
                for (x,y),v in pairs[d].items())
    assert abs(epath-e[d])<1e-13
    proxy = {(x,y):pairs[d][x,y]*pi[x]/px[x] for x,y in ab}
    tv = sum(abs(proxy[x,y]-pi[x]*power[d][x][y]) for x,y in ab)/2
    assert float(tv**2)<=float(Z)*e[d]/2+1.e-13
    print('T=%d d=%d I=%.9g D=%.9g var=%.9g TV=%.9g' %
          (T,d,I,D,var,tv))


for a,b in ((Q(1,10),Q(1,4)),(Q(1,1000),Q(1,100))):
    for T in (8,12):
        check(T,T//4,((1-a,a),(b,1-b)))
