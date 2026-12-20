"""Binary alternating-circle check. Integer path counts and certified log bounds.

The order of the variables is X0,Z0,X1,Z1,...,X(L-1),Z(L-1).
Each half bond uses the same two-by-two matrix [[p,q],[q,p]]. No other
checker is imported. Logs are enclosed by pairs of integers scaled by 10^18.
"""
from collections import Counter
from functools import lru_cache
from itertools import product

SCALE = 10**18
TERMS = 22
# At u <= 1/3 the discarded 2*atanh(u) terms after TERMS are below 1/SCALE.
assert 18*SCALE < 8*(2*TERMS+1)*3**(2*TERMS+1)


def series(a, b):
    """Lower integer approximation to SCALE * 2 atanh(a/b)."""
    assert 0 <= 3*a <= b
    return sum((2*SCALE*a**d)//(d*b**d) for d in range(1,2*TERMS,2))


LOG_TWO = series(1,3)


@lru_cache(maxsize=None)
def log_bounds(n):
    assert n >= 1
    j = n.bit_length()-1
    s = 1 << j
    lo = j*LOG_TWO + series(n-s,n+s)
    return lo, lo+(j+1)*(TERMS+1)  # one unit per floor plus the tail


def add(*args):
    return sum(x for x,y in args), sum(y for x,y in args)


def sub(x,y):
    return x[0]-y[1], x[1]-y[0]


def times(n,x):
    assert n >= 0
    return n*x[0], n*x[1]


def quotient(x,n):
    return x[0]//n, -((-x[1])//n)


def mi(table, positions):
    """The last coordinate is Y. The others hold the displayed path."""
    left = Counter()
    right = Counter()
    pairs = Counter()
    total = sum(table.values())
    for row,count in table.items():
        key = tuple(row[i] for i in positions)
        left[key] += count
        right[row[-1]] += count
        pairs[key,row[-1]] += count
    value = (0,0)
    for (key,y),count in pairs.items():
        ratio = sub(log_bounds(count*total),log_bounds(left[key]*right[y]))
        value = add(value,times(count,ratio))
    return quotient(value,total)


def check(p,q,L):
    assert p > q > 0 and L % 2 == 0
    M = ((p,q),(q,p))
    # Sum a path of n half-bonds, endpoints fixed, by exact recursion.
    powers = [((1,0),(0,1))]
    for _ in range(2*L):
        a = powers[-1]
        powers.append(tuple(tuple(sum(a[i][k]*M[k][j] for k in range(2))
                                  for j in range(2)) for i in range(2)))

    def trace(k):
        return powers[2*k][0][0] + powers[2*k][1][1]

    def heat_drop(k):
        # Eigenvalue normalization of the full step is (p+q)^2.
        return sub(log_bounds(trace(k)*(p+q)**(2*(L-k))), log_bounds(trace(L)))

    wrong_shortening = False
    tests = 0
    for b in range(1,L//4+1):
        table = {}
        # Keep all alternating variables through X_b. The opposite variable
        # Y=Z_(L/2) is at position L+1, leaving L-1 bonds for the return.
        for path in product(range(2),repeat=2*b+1):
            weight = 1
            for a,c in zip(path,path[1:]):
                weight *= M[a][c]
            for y in range(2):
                table[path+(y,)] = (weight * powers[L+1-2*b][path[-1]][y]
                                    * powers[L-1][y][path[0]])
        assert sum(table.values()) == trace(L)
        # Direct path enumeration on the smallest case tests both arc lengths.
        if L == 4:
            direct = Counter()
            for ring in product(range(2),repeat=2*L):
                value = 1
                for j in range(2*L):
                    value *= M[ring[j-1]][ring[j]]
                direct[ring[:2*b+1]+(ring[L+1],)] += value
            assert direct == table

        block = mi(table,range(0,2*b+1,2))
        limit = times(2,heat_drop(L-2*b+1))
        cost = (0,0)
        for i in range(b):
            x,z,w = 2*i,2*i+1,2*i+2
            single = mi(table,(z,))
            difference = sub(block,single)
            local = sub(mi(table,(x,z,w)),single)
            # Given the two neighbors, the midpoint adds no information on Y.
            markov = sub(mi(table,(x,z,w)),mi(table,(x,w)))
            assert markov[0] <= 0 <= markov[1]
            assert difference[0] >= 0 and difference[1] <= limit[0]
            assert local[0] >= 0
            cost = add(cost,local)
            tests += 1
        assert cost[1] <= limit[0]
        # A single shortened period used once for the entire block can fail.
        if b > 1 and cost[0] > times(2,heat_drop(L-1))[1]:
            wrong_shortening = True
    return tests, wrong_shortening


if __name__ == "__main__":
    results = [check(p,q,L) for p,q in [(3,1),(15,1)] for L in (4,6,8,10,12)]
    assert any(wrong for n,wrong in results)
    print("Alternating block inequalities,",sum(n for n,wrong in results),
          "positions, direct sums and shortened-period negative control pass")
