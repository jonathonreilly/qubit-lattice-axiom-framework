"""EP251. Compare the arc formula to enumeration on whole binary circles."""
from fractions import Fraction as F
from itertools import product

for n in (2, 3, 4):
    for p in (F(0), F(1, 17), F(1, 4), F(1, 2)):
        q, r = 1-p, 1-2*p
        a = (1+r**(n-1))/2
        b = 1-a
        def step(x, y):
            return p if x != y else q
        s, j, c, pos, neg = [F(0)]*5
        for word in product((0, 1), repeat=2*n):
            v = F(1)
            for k in range(2*n):
                if (k+1) % n:
                    v *= step(word[k], word[k+1])
            u = v*step(word[n-1], word[0])*step(word[-1], word[n])
            w = v*step(word[n-1], word[n])*step(word[-1], word[0])
            s += u
            j += w
            if u == w:
                c += u
            elif u > w:
                pos += u
            else:
                neg += w
        assert s == (1+r**n)**2 and j == 1+r**(2*n)
        if p < q:
            assert pos == 2*a*a*q*q and neg == 2*b*b*q*q
            assert c + 2*a*a*p*p + 2*b*b*q*q == j
        if not p:
            assert (s, c, j) == (4, 2, 2)
            assert s-j != 0  # catches a reconstruction using only common support
print("EP251 binary endpoint and support checks passed")
