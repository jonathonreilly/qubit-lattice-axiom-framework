"""SL47. Exact finite identities and deliberate failure controls, no Wilson sampling."""
from fractions import Fraction as F
from itertools import product
from math import prod, exp, log, sqrt, log1p, expm1

def h(s, pts):
    if s < 0:
        return F(0)
    a = [F(1)] + [F(0)]*s
    for x in pts:
        for i in range(1, s+1):
            a[i] += x*a[i-1]
    return a[-1]

def interpolate(v, pts):
    k = len(pts)
    coeff = [F(0)]*k
    bas = [F(1)]
    for i,z in enumerate(pts):
        u = h(v-i, pts[:i+1])
        for j,b in enumerate(bas):
            coeff[j] += b*u
        bas = [x-z*y for x,y in zip([0]+bas, bas+[0])]
    return coeff

def poly_at(p,x):
    return sum(a*x**j for j,a in enumerate(p))

def check_newton():
    worst = F(0)
    missing_tail = 0
    for z in ([F(1),F(49,50),F(3,5),F(3,5),F(1,3),F(0)],
              [F(1),F(7,8),F(1,2),F(1,100),F(0),F(0)]):
        for k in range(2,len(z)+1):
            for v in (1,2,4,9,25):
                coeff = interpolate(v,z[:k])
                B = prod(sum(u**i for i in range(v+1)) for u in z[1:])
                assert sum(map(abs,coeff)) <= 2*k*B*prod(1+u for u in z[1:])
                for x in z:
                    err = x**v-poly_at(coeff,x)
                    assert err == h(v-k,z[:k]+[x])*prod(x-u for u in z[:k])
                    assert abs(err) <= B*(sum(z[1:])/(k-1))**(k-1)
                    if err:
                        missing_tail += 1
                    worst = max(worst,abs(err))
    assert missing_tail and worst > 0
    print("Nonzero remainders caught on omitted points", missing_tail)
    # Testing each of two near-one nodes only by its bare degree fails.
    pts = [F(1),F(999,1000)]
    c = interpolate(100,pts)
    assert sum(map(abs,c)) > 100
    print("Two-node extrapolation absolute coefficient cost", round(float(sum(map(abs,c))),6))

def check_prefix():
    # Prefix identity on a nonuniform reversible four-label model.
    # Set L=1+rho chi_i chi_j. chi=+-1 and both signs have mass 1/2.
    for pi in ([F(1,4)]*4,[F(1,10),F(2,10),F(3,10),F(4,10)]):
        chi = [1,-1,-1,1]
        r = F(13,15)
        K = [[1+r*x*y for y in chi] for x in chi]
        H = sum(pi[i]*pi[j]*K[i][j]**2 for i,j in product(range(4),repeat=2))
        assert H == 1+r*r
        p = []
        for n in [4,2,1]:
            cur = F(0)
            for start in range(0,4,n):
                C = range(start,start+n)
                for i,j in product(C,C):
                    ip = sum(pi[t]*K[i][t]*K[j][t] for t in range(4))
                    cur += pi[i]*pi[j]*(ip/H)**2/sum(pi[t] for t in C)
            p.append(cur)
        assert p[0] == (1+r**4)/H**2 and p[0] <= p[1] <= p[2] == 1
        assert (p[1] == p[0]) == (pi[0] == pi[1])
        print("Prefix purities",*[str(x) for x in p])

def check_offset():
    # The slab reads the ordered pair of endpoints. Pairs share the slice at contact.
    P = [[F(4,5),F(1,5)],[F(1,5),F(4,5)]]
    pi = [F(1,2)]*2
    for u in (0,1,2,3):
        brute = F(0)
        for x in product(range(2),repeat=3+u):
            if x[:2] == (0,1) and x[-2:] == (0,1):
                brute += pi[x[0]]*prod(P[a][b] for a,b in zip(x,x[1:]))
        def read(lag):
            return pi[0]*P[0][1]**2*(1-F(3,5)**lag)/2
        assert brute == read(u) and brute != read(u+1)
    print("Omitting the width offset fails at all tested waits")

def controls():
    for L in (10**3,10**6,10**9):
        T = 4*log(L)
        k = int(sqrt(L)/log(L))
        assert k >= 2
        # One simple massive binary mode per spatial cell, frequency one.
        logH = L**3*log1p(exp(-T))
        # Lower shell count for massless bosons of frequency 2 pi |n|/L.
        n = int(L/T)
        bose = n**3*exp(-2*3.142*sqrt(3))
        # Splitting cost of an isolated bit of energy exp(-L^(1/3)).
        z = log(T)-L**(1/3)
        logloss = log(-expm1(-exp(z))) if z > -500 else z
        print("L, degree, massive log heat, Bose log heat floor, bit log cost",
              L,k,format(logH,'.5g'),format(bose,'.5g'),format(-logloss,'.5g'))
if __name__ == "__main__":
    check_prefix()
    check_newton()
    check_offset()
    controls()
