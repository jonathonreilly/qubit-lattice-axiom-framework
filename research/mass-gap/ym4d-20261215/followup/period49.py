"""CP49. Exact finite algebra, no Wilson draws. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product

def check(pi, z):
    # Markov refresh with actual nonuniform stationary masses.
    dims = range(len(pi))
    pairs = list(product(dims, repeat=2))
    def s(x, y, power=1):
        return 1 - z**power + (z**power / pi[y] if x == y else 0)
    def heat(k):
        return 1 + (len(pi) - 1) * z**(2*k)
    H = heat(1)
    J = {(x, y): s(x, y)**2 * pi[x] * pi[y] / H for x,y in pairs}
    def cross(p, q, l, r):
        x,y = p
        u,v = q
        return s(x,v,2*l+1)*s(u,y,2*r+1)/(H**(l+r)*s(x,y)*s(u,v))
    def cyclic(trial):
        return prod(s(x,trial[(i+1)%len(trial)][1])/s(x,y)
                    for i,(x,y) in enumerate(trial))
    assert sum(J.values()) == 1
    for m in range(3):
        for l in range(m+1):
            total, second = F(0), F(0)
            for p,q in product(pairs,repeat=2):
                cond = F(0)
                for aux in product(pairs,repeat=m):
                    trial = (p,)+aux[:l]+(q,)+aux[l:]
                    a = cyclic(trial)
                    w = prod(J[t] for t in aux)
                    cond += a*w
                    second += J[p]*J[q]*a*a*w
                assert cond == cross(p,q,l,m-l)
                total += J[p]*J[q]*cond
            assert total == heat(m+2)/H**(m+2) and second == 1
    def hinge(p,q,M,A):
        score = sum(2**(m+1)*F((m+1)**A,m+1)*sum(cross(p,q,l,m-l)
                  for l in range(m+1)) for m in range(M+1))
        return max(F(0),1-score)
    def Q(M,A):
        return sum(J[p]*J[q]*hinge(p,q,M,A) for p,q in product(pairs,repeat=2))
    if len(pi)==3:
        rhs = 2*(heat(2)/H**2-heat(3)/H**3)
        direct, avg, full = Q(0,0), Q(12,0), Q(4,1)
        assert H > 2 and direct > rhs > avg == full == 0
        print("three states H, direct Q, target, average Q12, full Q4",H,direct,rhs,avg,full)
    else:
        print("nonuniform H, direct Q, average Q2",H,Q(0,0),Q(2,0))
    print("conditional splits m=0,1,2 and both raw moments exact")

def prod(v):
    x = F(1)
    for t in v:
        x *= t
    return x

check([F(1,3)]*3,F(3,4))
check([F(999,1000),F(1,1000)],F(99999,100000))
# Direct test of hidden sign times an independent 3-state refresh.
# In H>2 the unaveraged series factors as a product of two resolvent entries.
def hidden(rho, z):
    w = F(3,4)
    H = (1+z*z)*(1+2*w*w)
    sig = 2/H
    pi = (1-rho,rho)
    states = list(product(range(2),range(3)))
    pairs = list(product(states,repeat=2))
    def kernel(p,q,long):
        a = F(p[0]==q[0])/pi[q[0]]-1
        b = 3*int(p[1]==q[1])-1
        return sum(f*t/(1-sig*t*t if long else 1)
                   for f,t in ((1,F(1)),(a,z),(b,w),(a*b,z*w)))
    S = {t:kernel(*t,False) for t in pairs}
    T = {t:kernel(*t,True) for t in pairs}
    J = {(x,y):S[x,y]**2*pi[x[0]]*pi[y[0]]/(9*H) for x,y in pairs}
    assert sum(J.values())==1
    Q = sum(J[x,y]*J[u,v]*max(0,1-2*T[x,v]*T[u,y]/(S[x,y]*S[u,v]))
            for (x,y),(u,v) in product(pairs,repeat=2))
    p = (1+z**4)*(1+2*w**4)/H**2
    c = (1+z**6)*(1+2*w**6)/H**3
    assert Q > 2*(p-c)
    print("hidden stationary",rho,"full Q, target (rounded)",f"{float(Q):.8f}",f"{float(2*(p-c)):.8f}")
for rho in (F(1,2),F(1,10**9)):
    hidden(rho,F(1)-F(1,10**9))
# Three shared circles. Integrate the product before clipping and test
# the actual event on the clipped edges. No independence of edges.
def triangle(z):
    H = 1+2*z*z
    pairs = list(product(range(3),repeat=2))
    def s(x,y,d=1):
        return 1+z**d*(3*int(x==y)-1)
    def ratio(p,q):
        x,y = p
        u,v = q
        return s(x,v)*s(u,y)/(s(x,y)*s(u,v))
    def c(p,q):
        return min(1,2*ratio(p,q))
    J = {p:s(*p)**2/(9*H) for p in pairs}
    for p,q in product(pairs,repeat=2):
        x,y = p
        u,v = q
        assert sum(J[w]*ratio(p,w)*ratio(w,q) for w in pairs)==s(x,u,2)*s(y,v,2)/(H*s(x,y)*s(u,v))
    direct = sum(J[p]*J[q]*(1-c(p,q)) for p,q in product(pairs,repeat=2))
    via = sum(J[p]*J[q]*J[w]*(1-max(c(p,q),c(p,w)*c(w,q))) for p,q,w in product(pairs,repeat=3))
    rhs = 2*((1+2*z**4)/H**2-(1+2*z**6)/H**3)
    assert via<rhs<direct
    print("triangle Q, target, direct Q (rounded)",*(f"{float(t):.8f}" for t in (via,rhs,direct)))
triangle(F(7,20))
