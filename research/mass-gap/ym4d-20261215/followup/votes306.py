"""Exact finite challenges for TV306, with no Wilson trajectory input."""
from fractions import Fraction as Q
from itertools import product


def main():
    # Counts suffice independently of the order within the child.
    wrong_threshold = False
    for width in (1, 2, 3):
        for a in product(range(width + 1), repeat=8):
            if sum(a) < 4 * width:
                continue
            distant = [sum(x for j, x in enumerate(a) if abs(i-j) > 1)
                       for i in range(8)]
            assert sum(x for u, x in zip(a, distant) if 2*u >= width) >= width
            if not any(2*u > width for u in a):
                wrong_threshold = True
    assert wrong_threshold  # Strict failure would miss the all-tied record.
    # Seven boxes, all distinct sets of four good boxes must meet.
    groups = [set(i for i in range(7) if n >> i & 1) for n in range(128)]
    good = [a for a in groups if len(a) >= 4]
    assert all(a & b for a in good for b in good)
    assert any(not a & b for a in groups for b in groups
               if len(a) == len(b) == 3)
    # Exact two-state reflection test. Given the child endpoint, the later
    # centered mark contracts by a transfer power. Compute the event joint
    # probability by summing all paths, independently of that shortcut.
    p = Q(1, 2**14)
    pi = (1-p, p)
    r = Q(3, 4)
    P = [[r*(i == j) + (1-r)*pi[j] for j in range(2)] for i in range(2)]
    for gap in (1, 2, 4):
        q = joint = late = Q(0)
        for path in product(range(2), repeat=4+gap):
            mass = pi[path[0]]
            for i, j in zip(path, path[1:]):
                mass *= P[i][j]
            late += path[-1] * mass
            if sum(path[:4]) >= 2:
                q += mass
                joint += path[-1] * mass
        assert late == p and joint > q*p
        assert (joint-q*p)**2 <= q * p * (1-p) * r**(2*gap)
    # Frozen and slowly refreshed failures persist even with small prior.
    N = 2**16
    assert p * (1-Q(1,N)) > Q(100,N**2)
    # Sum the covariance comparison with exact displacement multiplicities
    # on the anisotropic grid. The long side contributes linearly to the
    # number of pairs at each fixed time difference.
    for side in (2,3,4):
        for span in (1, side, 4*side, 32*side):
            energy = Q(0)
            for a,b,c in product(range(side), repeat=3):
                count = (side-a)*(side-b)*(side-c)*2**sum(x > 0 for x in (a,b,c))
                for t in range(span):
                    mult = count*(span-t)*(1+(t>0))
                    energy += Q(mult, (1+max(a,b,c,t))**2)
            average = energy / (side**3*span)**2
            assert average <= Q(32,side*max(side,span))
            if span == 32*side:
                assert average > Q(2,span**2)
    # Equal priors are essential to this particular discrepancy normalization.
    u = [Q(1, 4),Q(1, 4),Q(1, 2)]
    v = [Q(1, 3),Q(2, 3),Q(0)]
    avg = [(x+y)/2 for x,y in zip(u,v)]
    a = [x/t-1 for x,t in zip(u,avg)]
    first = sum(x*t for x,t in zip(a,u))
    second = sum(x*t for x,t in zip(a,v))
    chi = sum(x*x*t for x,t in zip(a,avg))
    assert first == -second == chi and chi > 0
    assert (first-second)**2 == 4*chi**2
    assert (first-second)**2 > chi**2
    # Compare the two algebraic scales independently of the unknown constants.
    for a in (8, 16, 32):
        h = Q(1, a)
        ws, wd, margin = h**2, h**8, h**3
        assert ws*wd/margin**2 == h**4 and wd/margin**2 == h**2
        assert ws > margin > 18*wd
        ws, wd, margin = h**4, h**4, h**3
        assert wd > margin**2 and ws/margin == h
    print("TV306 child deficits, vote ties, reflected pairs and adverse scales")


if __name__ == "__main__":
    main()
