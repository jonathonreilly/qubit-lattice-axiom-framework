"""Finite controls for PT303. Python standard library, exact rational arithmetic."""
from fractions import Fraction as F


def well(n):
    q, r = 1 - F(3, n), F(1, n*n)
    N = 2*n + 1
    weights = [r**min(i, N-1-i) for i in range(N)]
    pi = [w/sum(weights) for w in weights]
    # Construct from edge conductances rather than directed moves.
    c = [min(pi[i], pi[i+1])*q/(2 if i in (n-1, n) else 1)
         for i in range(N-1)]
    transitions = [{i: F(1)} for i in range(N)]
    for i, weight in enumerate(c):
        for a, b in ((i, i+1), (i+1, i)):
            transitions[a][b] = weight/pi[a]
            transitions[a][a] -= transitions[a][b]
    assert all(sum(row.values()) == 1 and min(row.values()) > 0
               for row in transitions)
    for i, row in enumerate(transitions):
        assert row[i] >= F(2, n)
        for j, p in row.items():
            assert pi[i]*p == pi[j]*transitions[j][i]
            if i != j:
                assert p*transitions[j][i] <= r
    trace = sum(row[i] for i, row in enumerate(transitions))
    assert trace < 8 and 1/sum(1/x for x in c) >= q*r**n/(12*n)
    assert pi[0]*pi[-1] >= F(1, 9)
    return pi, transitions, trace


def controls(n):
    pi, P, trace = well(n)
    z = [F(i-n, n) for i in range(2*n+1)]
    h = F(2, n)
    cells = {x//h for x in z}
    mass = {k: F(0) for k in cells}
    ret = mass.copy()
    cross = F(0)
    # A monotone ramp with a missing interval.
    def ramp(x):
        return max(F(0), min(x, F(1, 2))+F(1, 2)) - max(
            F(0), min(x, F(1, 4))+F(1, 4))
    energy = F(0)
    for i, row in enumerate(P):
        for j, p in row.items():
            x, y, w = z[i], z[j], pi[i]*p
            mass[x//h] += w
            if abs(x//h - y//h) <= 1:
                ret[x//h] += w
            if x <= 0 < y:
                cross += w
            energy += w*(ramp(y)-ramp(x))**2/2
    assert cross == pi[n]*P[n][n+1]
    directed = sum(ret[k]/mass[k] for k in cells)
    assert directed == len(cells) and directed > trace
    assert 0 < energy <= F(1, 2*n*n)
    # For n large, the bare trace would falsely leave a positive length.
    if n >= 128:
        assert 6*h*trace < 1 < 6*h*directed


def arm_check():
    # Time-even mark of two rows from a fair sign chain. The sum of
    # endpoint signs exactly attains g_Z = g_1/2.
    for q in (F(1, 2), F(1, 17), F(1, 10**15)):
        states = (-1, 1)
        v, c = F(0), F(0)
        for x in states:
            for y in states:
                for z in states:
                    w = (q if x != y else 1-q)*(q if y != z else 1-q)/2
                    v += w*(x+y)**2
                    c += w*(x+y)*(y+z)
        assert 1-c/v == q and 1-c/v < 2*q


if __name__ == "__main__":
    for size in (8, 17, 32, 64, 128, 160):
        controls(size)
    arm_check()
    print("PT303 rational controls passed")
