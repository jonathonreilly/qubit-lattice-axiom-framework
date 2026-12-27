"""Finite algebra controls for VL220x, Python 3 standard library only."""
from fractions import Fraction as Q
from itertools import product

def check():
    # Positive reversible walk on the cycle. V = N^2. The Lipschitz
    # triangle coordinate moves at most 1/N and has exact scaled energy.
    for n in (4, 8, 16, 32):
        v = n*n
        x = [Q(min(i, n-i),n) for i in range(n)]
        def p(f, i):
            return (f[i-1] + 2*f[i] + f[(i+1)%n])/4
        def avg(f):
            return sum(f)/Q(n)
        def dot(f,g):
            return avg([u*w for u,w in zip(f,g)])
        pg = [p(x,i) for i in range(n)]
        f = [u+w for u,w in zip(x,pg)]
        pf = [p(f,i) for i in range(n)]
        assert avg(x) == Q(1,4)
        assert 2*v*(dot(x,x)-dot(x,pg)) == Q(1,2)
        var = dot(x,x)-dot(pg,pg)
        assert var == dot(f,[u-w for u,w in zip(x,pg)])
        assert 0 < var <= dot(f,f)-dot(f,pf)
        for i in range(n):
            for steps in product((-1,0,1), repeat=3):
                j, forward, backward = i, Q(0), Q(0)
                for step in steps:
                    k = (j+step)%n
                    forward += x[k] - pg[j]
                    backward += x[j] - pg[k]
                    j = k
                    assert forward-backward == f[j]-f[i]
        pair = [[Q((k==i)*2 + ((i-k)%n in (1,n-1)),4*n)
                 for k in range(n)] for i in range(n)]
        levels = sorted(set(x))
        # Integrated crossing of thresholds for g(q)=q^2,
        # including endpoints with equal coordinate values.
        twice = Q(0)
        for lo, hi in zip(levels,levels[1:]):
            flux = sum(pair[i][j] for i,j in product(range(n),repeat=2)
                       if x[i]<=lo<x[j])
            twice += 2*(hi*hi-lo*lo)*flux
        assert twice == sum(pair[i][j]*abs(x[i]**2-x[j]**2)
                            for i,j in product(range(n),repeat=2))
    # Exact dyadic prefixes.
    for level in range(10):
        m=2**level
        for j in range(m+1):
            z=0
            for k in range(level+1):
                step=m//(2**k)
                if j & step:
                    assert z%step==0
                    z+=step
            assert z==j
    # Ratio 1 - 2^{-V} gives uniform exponential moments of V*jump^2
    # (base 2 here), while 1 - 1/V does not. Flux at volume time differs.
    for v in (8, 27, 64, 125):
        slow = Q(1,2**v)
        fast = Q(1,v)
        assert 1 + (2**v-1)*slow/2 < Q(3,2)
        assert 1 + (2**v-1)*fast/2 > v
        assert 1-(1-slow)**v <= v*slow < Q(1,10)
        assert 1-(1-fast)**v > Q(1,2)
    # Sharing a latent bit across draws changes the selected joint law.
    for n in range(2,8):
        independent = Q(2,2**n)
        common = Q(1)
        assert independent < common
    print("VL220x rational identities and finite failure controls passed.")

if __name__ == "__main__":
    check()
