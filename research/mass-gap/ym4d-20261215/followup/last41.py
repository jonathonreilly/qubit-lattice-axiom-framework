"""LS41 diagnostic. Exact binary channels, not a Wilson path computation."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, prod


def test(b, c, n=4):
    # Shared fair bit a, local independent fair bits w_i. Given both,
    # signs are independent with means b a + c w_i at each placement.
    assert abs(b) + abs(c) <= F(1, 2)
    bits = (-1, 1)
    words = list(product(bits, repeat=n))
    mu, v = b*b + c*c, b*b
    P = {(s,t):sum(prod((1 + b*a*(x+y) + mu*x*y)/4
                        for x,y in zip(s,t)) for a in bits)/2
         for s,t in product(words, repeat=2)}
    assert sum(P.values()) == 1 and min(P.values()) > 0
    left = {s:sum(P[s,t] for t in words) for s in words}
    Q = {(s,t):left[s]*left[t] for s,t in P}
    assert sum(Q.values()) == 1
    S, B = {}, {}
    for s,t in P:
        vals = []
        for i in range(n):
            a = [(x[i],p) for x,p in left.items() if x[:i]==s[:i]]
            d = [(y[i],p) for (x,y),p in P.items()
                 if x[:i]==s[:i] and y[:i]==t[:i]]
            pm, rm = (sum(x*p for x,p in z)/sum(p for x,p in z) for z in (a,d))
            assert abs(pm) <= b and abs(rm) <= b
            vals.append(((s[i]-pm)*t[i], pm*rm))
        S[s,t], B[s,t] = (sum(z)/n for z in zip(*vals))
    avg = lambda p,f:sum(p[x]*f[x] for x in p)
    assert avg(P,S) == mu - avg(P,B) >= mu - v
    assert all(sum(Q[s,t]*S[s,t] for s in words) == 0 for t in words)
    I = fsum(float(p)*log(p/Q[key]) for key,p in P.items())
    lower = n*(mu-v)**2/8
    assert I >= float(lower)-1e-14
    for k in range(15):
        t = 2.**-k
        assert fsum(float(q)*exp(t*n*S[x]-2*n*t*t) for x,q in Q.items()) <= 1+1e-14
    print("b c mu v E_P[S] KL lower", b, c, mu, v, avg(P,S),
          format(I,".9f"), lower)


if __name__ == "__main__":
    test(F(1,12),F(1,3))
    test(F(1,3),F(0))
    test(F(0),F(1,3))
    for d,th in product((0,1,F(5,2)),(1,4,10)):
        x = F(3-d,3+2*th)
        assert 0 < x < 1 and 2*th*x == 3-3*x-d
    # In the static control the whole dependence passes through one fair bit.
    # Using v=0 for every n would contradict the one-bit information bound.
    n=1000
    assert n*F(1,9)**2/8 > log(2)
    print("static n=1000 forced-v-zero lower",n*F(1,9)**2/8,"> log 2")
    print("equalized exponents checked")
