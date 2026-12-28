"""CF238. Tests for exact matching, by Newton identities on the fibres."""
from fractions import Fraction as F
from math import comb


def polynomial(k, x):
    # Unscaled slots (2+cos)/3, T_k(3z-2)=x, ascending coefficients.
    p, q = [1], [-2, 3]
    for _ in range(1, k):
        out = [0]*(len(q)+1)
        for i, y in enumerate(q):
            out[i] -= 4*y
            out[i+1] += 6*y
        for i, y in enumerate(p):
            out[i] -= y
        p, q = q, out
    q[0] -= x
    return [F(y, q[-1]) for y in reversed(q)]


def powers(k, x, cap):
    c = polynomial(k, x)
    p = [k]
    for r in range(1, cap+1):
        val = -sum(c[j]*p[r-j] for j in range(1, min(r-1,k)+1))
        if r <= k:
            val -= r*c[r]
        p.append(val)
    return p


def campaigns():
    for h in range(1, 7):
        weights = [(-1)**(h-i)*comb(2*h, i)*comb(2*h-i-1, h-i)
                   for i in range(h+1)]
        assert sum(map(abs, weights)) <= 8**h
        for k in range(1, 6):
            cap = k*(h+1)
            columns = [powers(k, F(i, h)-1, cap) for i in range(h+1)]
            diff = [sum(w*col[r] for w, col in zip(weights, columns))-z
                    for r, z in enumerate(powers(k, F(1), cap))]
            assert not any(diff[:cap])
            # One more trace really can separate these controls.
            assert diff[cap] != 0
            # Removing the extra fibre gives a nonzero first-moment defect.
            assert sum(w*c[1] for w, c in zip(weights, columns)) != 0


def matrix(mu):
    n = len(mu)
    x = [[F(0)]*n for _ in range(n)]
    for j, (a,b) in enumerate(zip(mu, mu[1:]+[F(0)])):
        for i in range(n):
            if i < j:
                x[i][i] += a-b
            else:
                for l in range(j,n):
                    x[i][l] += (a-b)/(n-j)
    assert all(sum(row) == 1 and min(row) > 0 for row in x)
    for j, y in enumerate(mu):
        # Difference between one coordinate and its remaining block.
        if not j:
            v = [1]*n
        else:
            v = [0]*(j-1) + [n-j] + [-1]*(n-j)
        assert [sum(a*b for a,b in zip(row,v)) for row in x] == [y*b for b in v]
    return x


if __name__ == "__main__":
    campaigns()
    v = F(49, 50)
    matrix([F(1), v*F(2,3), v*F(2,3)])
    matrix([F(1), v, v/3])
    print("Fibre moments agree through the claimed index and differ at the next.")
    print("Nested averaging recovers the finite positive spectra.")
