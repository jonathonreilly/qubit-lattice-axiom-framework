"""MA62 finite checks, standard library. No interacting heat extrapolation."""
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from itertools import product
from math import exp, log, pi, sin, cos


def slab(n, b, u, v, a, reverse=False):
    return frozenset((a+i*3*u, j*3*v, i % 2, (j % 2)^reverse)
                     for i in range(n) for j in range(b))


def refl(B, k, d, cut):
    out = []
    for z in B:
        y = list(z)
        y[k] = 2*cut-z[k]-d
        y[k+2] ^= 1
        out.append(tuple(y))
    return frozenset(out)


def turn_geometry():
    checks = 0
    for n, b, u, v in product((2, 4, 10), (1, 2, 3, 4), (2, 3, 7), (2, 4, 9)):
        W = (3*b-2)*v
        gap = 0
        while u + gap*3*u//2 < W + 2*v:
            gap += 2
        a = u+gap*3*u//2
        B = slab(n, b, u, v, a)
        J = refl(B, 0, u, 0)
        full = slab(2*n+gap, b, u, v, -a-(3*n-2)*u)
        assert B|J <= full and len(full-(B|J)) == b*gap
        assert all(t>x+v for t, x, *_ in B)
        assert all(t+u<x for t, x, *_ in J)
        for D, cut in ((B,W+v),(J,-v)):
            assert all((t>cut and x+v<cut) or (t+u<cut and x>cut)
                       for t,x,*_ in D)
            pair = D | refl(D,1,v,cut)
            if D == J:
                pair = refl(pair,0,u,0)
                pair = frozenset((t,x+3*b*v,i,j) for t,x,i,j in pair)
            assert pair == slab(n,2*b,u,v,a,reverse=(D==J and b%2==1))
            checks += 1
    # A single skipped cell reverses the orientation of the second half.
    assert not slab(2,1,2,2,5) <= slab(5,1,2,2,-13)
    print("signed box placements",checks,"odd skipped-cell defect detected")


def bit_kernel(p, z):
    return ((1-p+p*z, p*(1-z)), ((1-p)*(1-z), p+(1-p)*z))


def event_prob(p, z, allowed, n):
    # Directly sum the exact chain on all ordered endpoint records.
    U = bit_kernel(p,z)
    G = bit_kernel(p,z*z)
    ans = Q(0)
    for pairs in product(allowed, repeat=n):
        seq = [e if i%2==0 else e[::-1] for i,e in enumerate(pairs)]
        prob = (1-p,p)[seq[0][0]]
        for i,(x,y) in enumerate(seq):
            prob *= U[x][y]
            if i+1 < n:
                prob *= G[y][seq[i+1][0]]
        ans += prob
    return ans


def chain():
    count = 0
    for p,z in product((Q(1,19),Q(2,5)),(Q(1,2),Q(999,1000))):
        for mask in range(1,16):
            allowed = [xy for j,xy in enumerate(product((0,1),repeat=2)) if mask>>j & 1]
            a,b,c,d = (event_prob(p,z,allowed,n) for n in (1,2,4,6))
            assert c*c <= b*d
            assert c >= a-6*(a-b)
            if mask==2:
                U = bit_kernel(p,z)
                G = bit_kernel(p,z*z)
                assert b/a == G[1][1]*U[1][0]
                assert c/b == G[0][0]*U[0][1]*G[1][1]*U[1][0]
            count+=1
    p,z = Q(1,10**10), Q(1,2)
    a,b,c = (event_prob(p,z,[(0,1)],n) for n in (1,2,4))
    assert c/b < (b/a)**2
    print("rational ordered event tests",count,"pair vs four",float(b/a),float(c/b))


def wilson():
    # One actual Wilson link with all six staples equal. Polar angle t,
    # Gibbs density proportional to exp(6 beta cos(t))*sin(t)^2.
    # Use deterministic midpoint integration for its conditional median.
    beta = 1.5
    def integ(b, n):
        s = 0.
        for i in range(n):
            t = (i+.5)*b/n
            s += exp(6*beta*(cos(t)-1))*sin(t)**2
        return b*s/n
    lo,hi = 0.,pi
    norm = integ(pi,2048)
    for _ in range(38):
        mid = (lo+hi)/2
        if integ(mid,2048) < norm/2:
            lo = mid
        else:
            hi = mid
    ratio = integ(mid,8192)/integ(pi,8192)
    assert abs(ratio-.5)<1e-6 and cos(mid)>.5
    print("six equal staples beta=1.5 median angle %.8f, finer mass %.9f"%(mid,ratio))
    # Conditional-quantile events on isolated links have product law.
    p = Q(1,2)
    assert p**16 >= (p**4/p**2)**216
    # Finite trace folding on a nonsymmetric marked transfer.
    # K=[[2,3],[1,5]], K^* K = [[5,11],[11,34]].
    K = ((2,3),(1,5))
    for n in (1,2,3,4,5):
        total = 0
        for z in product((0,1),repeat=2*n):
            w = 1
            for i in range(2*n):
                x,y = z[i-1],z[i]
                w *= K[x][y] if i%2==0 else K[y][x]
            total += w
        assert total <= sum(v*v for row in K for v in row)**n
        if n==1:
            assert total > sum(K[i][j]*K[j][i] for i,j in product(range(2),repeat=2))
    print("alternating trace fold, missing adjoint defect detected")


def controls():
    with localcontext() as ctx:
        ctx.prec = 60
        for j in (5,10,20,40):
            p = Decimal(-j).exp()
            forward = p*(2*p).ln()+(1-p)*(2-2*p).ln()
            reverse = -(4*p*(1-p)).ln()/2
            assert forward<Decimal(2).ln() and reverse>Decimal(j)/2-Decimal(2).ln()
    # For a near-static rare bit, both disjoint terms approach one.
    p = Q(1,10**8)
    R = bit_kernel(p,Q(99999999,10**8))
    x = sum(float(R[i][i])**432 for i in range(2))
    assert 1.999<x<2
    print("two disjoint near-static labels, log sum %.9f, log two %.9f"%(log(x),log(2)))
    for t in (1,20,2000):
        massless = ((2+t)/(3+t))**3
        with localcontext() as ctx:
            ctx.prec = 60
            massive = float(Decimal(-t-1).exp()/Decimal(-t).exp())
        assert massless < 1 and abs(massive-exp(-1))<1e-12
        print("wait %d, one-unit ratios massless %.9f gapped %.9f"%(t,massless,massive))
    assert massless > .998
    print("exact finite identities and floating diagnostics, no Wilson pressure bound")


if __name__ == "__main__":
    turn_geometry()
    chain()
    wilson()
    controls()

