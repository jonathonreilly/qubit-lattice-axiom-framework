"""DP278 exact coefficient checks on a non-transitive conflict graph."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import factorial, prod

N = 4
I = range(N)


def conflict(x, y):
    return abs(x-y) <= 1


def allowed(xs, h):
    # A component has size >=3 iff its graph contains a two-edge path.
    return all(sum(conflict(x,y) for y in xs) <= h for x in xs)


def graph(weights, h, wrong=False):
    objects = [((x,), weights[x]) for x in I]
    if h == 2:
        objects.extend(((x,y), F(weights[x]*weights[y], 1 if wrong or x != y else 2))
                       for x,y in combinations_with_replacement(I, 2) if conflict(x,y))
    out = [F(0)]*(2*N+1)
    def rec(a, used, val):
        out[len(used)] += val
        for j in range(a,len(objects)):
            vs,w = objects[j]
            if all(not conflict(x,y) for x in vs for y in used):
                rec(j+1,used+vs,val*w)
    rec(0,(),F(1))
    return out


def test():
    # Compare the set enumeration with ordered tuples through degree five.
    for ws in [(1,-1,2,-3),(-2,4,3,0)]:
        for h in [1,2]:
            p = graph(ws,h)
            for k in range(6):
                num = sum(prod(ws[i] for i in xs)
                          for xs in product(I,repeat=k) if allowed(xs,h))
                assert p[k] == F(num, factorial(k))
                if k <= h:
                    assert p[k] == F(sum(ws)**k,factorial(k))
        assert graph(ws,2,True)[2] != graph(ws,2)[2]
    # Four independent two-state fields with nonconstant response profiles.
    responses = [(1,-1,1,1),(-1,-1,0,1),(0,1,-1,0)]
    average = [[F(0)]*(2*N+1) for _ in range(2)]
    full = [F(0)]*(2*N+1)
    for a,b,c,d in product(responses,repeat=4):
        ws = [(a[i]-b[i])*(c[i]-d[i]) for i in I]
        for h in [1,2]:
            for k,v in enumerate(graph(ws,h)):
                average[h-1][k] += v
        for k in range(len(full)):
            full[k] += F(sum(ws)**k,factorial(k))
    assert all(0 <= a <= b <= c for a,b,c in zip(*average,full))
    assert average[0][2] < average[1][2] == full[2]
    assert all(v == 0 for v in full[1::2])


if __name__ == "__main__":
    test()
    print("DP278 exact tuple coefficients, shared marks and loop factorial passed")
