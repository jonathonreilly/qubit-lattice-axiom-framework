"""Finite checks for S19.1–8; not an independent proof."""
import itertools
import math
import random

def bit_weight(t, r):
    return sum(math.exp(-t*(1-s*r)) for s in (-1,1))/2

def check_tilt():
    # Sum the original beta-weighted uniform bit measure with the same tilted
    # signed actions. Compare to the direct local change of coupling.
    rs = [-.93, .0, .971, .33, -.17, .523]
    S = {0,2,5}
    beta = 8.
    z = math.prod(bit_weight(beta,r) for r in rs)
    num = 0.
    for bits in itertools.product((-1,1),repeat=len(rs)):
        h = [1-s*r for s,r in zip(bits,rs)]
        num += math.exp(-beta*sum(h)+(beta-1)*sum(h[j] for j in S))/2**len(rs)
    assert math.isclose(num/z, math.prod(bit_weight(1 if j in S else beta,r)
                     for j,r in enumerate(rs))/z,rel_tol=1e-13)
    print('same-bit tilt normalization: passed')

def check_fold():
    # Preserve orientation types and all four unequal period lengths.
    n=(4,5,4,6)
    orientations=list(itertools.combinations(range(4),2))
    rng=random.Random(19)
    masks=[set() for _ in orientations]
    sites=list(itertools.product(*(range(p) for p in n)))
    for k in range(6):
        masks[k] = set(rng.sample(sites, 5+2*k))
    # Entry j for crossing marks; j or j+1 for tangential marks.
    def end_count(branch, k):
        coord=tuple(j if ax in orientations[k] else (j+side)%n[ax]
                    for ax,(j,side) in enumerate(branch))
        return int(coord in masks[k])
    choices=[list(itertools.product(range(p),(0,1))) for p in n]
    branches=list(itertools.product(*choices))
    V=math.prod(n)
    for k in range(6):
        total=sum(end_count(b,k) for b in branches)
        assert total*V == len(masks[k])*len(branches)
    print('mixed orientation end count: passed',len(branches),'branches')

def check_scaling():
    A=6-3*math.sqrt(3)
    assert 0 < A < 1
    assert abs(A-6*(1-math.cos(math.pi/6)))<1e-14
    rng=random.Random(191)
    for _ in range(10000):
        th=[math.pi*rng.random() for _ in range(6)]
        if sum(th)>=math.pi:
            assert sum(1-math.cos(q) for q in th)>=A-1e-14
    assert math.isclose(sum(1-math.cos(math.pi/6) for _ in range(6)), A,
                        abs_tol=1e-14)
    def logx(beta,c,d):
        lnN=3*c*beta
        wb=math.log(beta)
        lnW=max(lnN,wb)+math.log1p(math.exp(-abs(lnN-wb)))
        return lnN+d*beta+lnW+27*wb-A*beta
    for beta in (5000.,10000.,20000.):
        x1=logx(beta,.11,.11)
        x2=logx(beta,.12,.12)
        assert x2>0
        # auxiliary period budget x^(1/2) in logarithms
        if x1 > -700:
            assert math.isclose(x1/2, math.log(math.sqrt(math.exp(x1))), rel_tol=1e-13, abs_tol=1e-13)
    assert logx(20000,.11,.11)<0
    def logs(beta,c,d):
        return (3*c+d-A)*beta+27*math.log(beta)
    assert logs(200000,.2,.2)<0<logs(200000,.21,.21)
    print('bounded heat exponent alpha/4:',A/4,'scale budget c=.20,.21:',logs(200000,.2,.2),logs(200000,.21,.21))
    print('alpha =',A,'alpha/7 =',A/7)
    print('scale separation (c=.11 passes, c=.12 fails) at beta=20000:',
          logx(20000,.11,.11),logx(20000,.12,.12))
    h=1/(-math.expm1(-4*math.pi*.001))
    assert h>1.1
    print('massless sign-trivial heat at u/n=.001:',h)

if __name__=='__main__':
    check_tilt(); check_fold(); check_scaling()
