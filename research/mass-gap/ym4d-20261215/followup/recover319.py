"""HR319. Fraction and integer-root checks for Haar and cell recovery."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt


def mom(j):
    # Half trace of a Haar SU(2) plaquette is a uniform S^3 coordinate.
    a = j//2
    return F(0) if j%2 else F(comb(2*a,a),(a+1)*4**a)


def sphere():
    # In each link separately, t is a unit linear form when the rest are fixed.
    # Average about that axis. The degree-3 residual of t^4 is the same on all
    # four links, so all four I-P_i leave this residual unchanged.
    for j in range(4):
        assert mom(j+4)-F(3,4)*mom(j+2)+mom(j)/16 == 0
    assert 1-F(3,4)+F(1,16) == F(5,16)  # residual at identity
    d,S,j = 3,4,4
    assert 3*j <= d*S < 4*j  # replacing degree 4 by 3 would kill a real term
    # Empirical observation t=0 projected to degree 2 has signed density 2-4t^2.
    for j in range(3):
        assert 2*mom(j)-4*mom(j+2) == int(j == 0)
    assert 2-4 < 0
    # Explicit admissible degree with e < 3 and a geometric majorant.
    d,beta,s = 2048,4,8
    h = 2+isqrt(comb(d+4,4))
    u = 6*s**3*F(h*3**(18*beta),2**(d//4))
    assert u < 1 and u/(1-u) < F(1,10**90)
    assert (d//2+1)**(s*(s//2)**2) > 2**(10*s*(s//2)**2)
    print('SU(2) Haar, four-link degree, negative projection and degree passed')


def mat(fn):
    return [[fn(i,j) for j in range(3)] for i in range(3)]


def mul(A,B):
    return mat(lambda i,j: sum(A[i][k]*B[k][j] for k in range(3)))


def power(A,n):
    assert n >= 1
    if n == 1:
        return A
    B = power(A,n//2)
    C = mul(B,B)
    return mul(C,A) if n%2 else C


def tr(A):
    return sum(A[i][i] for i in range(3))


def root(x,upper):
    scale = 10**48
    a = isqrt(x.numerator*scale**2//x.denominator)
    return F(a+int(upper),scale)


def finite_transfer():
    # Uniform reversible transfer. P forgets the first two states' split.
    v,w = (1,1,-2),(1,-1,0)
    lam,mu = F(3,4),F(1,4)
    R = mat(lambda i,j: F(1,3)+lam*v[i]*v[j]/6+mu*w[i]*w[j]/2)
    assert min(map(min,R)) > 0 and all(sum(row)==1 for row in R)
    P = mat(lambda i,j: F(1,3)+F(v[i]*v[j],6))
    assert mul(P,P)==P
    b,delta = 12,F(1,500)
    Z = lambda t: 1+lam**t+mu**t
    B = power(R,b//2)
    D = mat(lambda i,j: B[i][j]**2/Z(b))
    assert sum(map(sum,D))==1
    DP = mul(P,mul(D,P))
    BP = mul(P,mul(B,P))
    idx = list(product(range(3),repeat=2))
    for i,j in idx:
        assert abs(DP[i][j]-D[i][j]) <= delta*D[i][j]
        assert abs(BP[i][j]-B[i][j]) <= delta*B[i][j]
    # Multiply H by sqrt(Z_b) everywhere. This H is already cell-constant.
    lo,hi = [mat(lambda i,j: root(DP[i][j]*Z(b),u)) for u in (False,True)]
    assert mul(P,mul(lo,P))==lo
    assert any(lo[i][j]>BP[i][j] for i,j in idx)  # projection and root differ
    gamma = 1+delta
    for i,j in idx:
        assert B[i][j]/gamma <= lo[i][j] <= hi[i][j] <= B[i][j]*gamma
    for k in (1,2,4):
        t = 2*k
        exact = Z(k*b)
        lower,upper = power(lo,t),power(hi,t)
        assert tr(power(B,t))==exact
        assert (1-2*delta)**t*exact <= tr(lower) <= tr(upper) <= (1+2*delta)**t*exact
        # Trace quotient, gamma <= exp(delta), and exact interpolation.
        q = (2*k+1)*b//2
        assert Z(k*b)**(2*k-1) <= Z(b)*Z(q)**(2*k-2)
        ratio = Z(q)/Z(k*b)
        rlo,rhi = tr(power(lo,t+1))/tr(upper),tr(power(hi,t+1))/tr(lower)
        assert ratio/gamma**(4*k+1) <= rlo <= rhi <= ratio*gamma**(4*k+1)
        assert rhi/gamma**(4*k+1) <= 1
        # Independent normalization of each width-2 slab factor, p=kb+2.
        arc,slab = power(B,t),power(R,2)
        den = tr(mul(arc,slab))
        assert den == Z(k*b+2)
        dnlo,dnhi = tr(mul(lower,slab)),tr(mul(upper,slab))
        for i,j in idx:
            prob = arc[i][j]*slab[j][i]/den
            pl = lower[i][j]*slab[j][i]/dnhi
            pu = upper[i][j]*slab[j][i]/dnlo
            assert prob/gamma**(4*k) <= pl <= pu <= prob*gamma**(4*k)
    # The full fourth trace can pass when Z_b^(-2) alone fails.
    x = F(13,100)
    assert 1/(1+x)**2 < F(79,100) < (1+x*x)/(1+x)**2
    print('even traces, pressure and window normalization passed')


def sampling():
    # Exhaust the samples of size two under a reset with tiny retained volume.
    eps = F(1,10**20)
    base = (eps,eps,1-2*eps)
    prob = (F(2,5),F(1,2),F(1,10))
    idx = list(product(range(3),repeat=2))
    weight = {(i,j):base[i]*base[j] for i,j in idx}
    mass = {(i,j):prob[i]*prob[j] for i,j in idx}
    keep = list(product(range(2),repeat=2))
    volume = sum(weight[i] for i in keep)
    peak = max(mass[i]/weight[i] for i in keep)
    assert volume*peak==1 and peak > 10**30
    N = 2
    m1 = m2 = F(0)
    for a,b in product(idx,repeat=2):
        dev = {i:F((i==a)+(i==b),N)-mass[i] for i in keep}
        x = sum(abs(v) for v in dev.values())**2
        y = sum(dev[i]**2/weight[i] for i in keep)
        assert x <= volume*y
        m1 += mass[a]*mass[b]*x
        m2 += mass[a]*mass[b]*y
    assert m2 == sum(mass[i]*(1-mass[i])/weight[i]/N for i in keep)
    assert m1 <= volume*m2 <= volume*len(keep)*peak/N
    for a,b in product(range(-5,6),range(6)):
        assert (max(0,a)-b)**2 <= abs(a*abs(a)-b*b)
    print('localized coefficient variance and clipping passed')


def controls():
    m,b = 20,160
    threshold = F(79,100)
    for lam,passes in [(1-F(1,m),True),(1-F(1,m*m),False)]:
        x = lam**b
        purity = (1+x*x)/(1+x)**2
        assert (purity>=threshold)==passes
        eta = F(1,10**50)
        p11 = (eta+(1-eta)*lam**(b//2))**2/(1+x)
        if not passes:
            assert p11 > F(1,3)
            # Replace the pair by its constant projection, a false pass.
            c = F(1,4)
            assert purity < threshold < 16*c*c
    # pi < 22/7. Geometric upper bound on the exponential tail after term 19.
    z = F(22,7)
    upper = sum(z**i/factorial(i) for i in range(20))
    upper += z**20/factorial(20)/(1-z/21)
    assert upper < 24 and F(23,24)**12 < threshold
    print('tiny hidden state, gapped sign and compact massless controls passed')


if __name__ == '__main__':
    sphere()
    finite_transfer()
    sampling()
    controls()
