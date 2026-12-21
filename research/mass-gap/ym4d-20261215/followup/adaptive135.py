"""Exact finite controls for AD135. Python 3.12, -B -W error."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def block_test():
    # r=64, k=16. Change the bit according to past answers, and stop
    # early on a negative excursion. Check change of law at the stop.
    r, k, d = 64, 16, F(1, 16)
    law = {(0, 1, 0): F(1)}
    for step in range(k):
        nxt = defaultdict(F)
        for (score, last, stop), mass in law.items():
            if score <= -3:
                nxt[score, last, stop] += mass
                continue
            for sigma in (-1, 1):
                move = last * sigma
                nxt[score + move, sigma, step+1] += mass * (1+d*move)/2
        law = nxt
    # Enumerate unweighted full paths. Use the closed likelihood at the
    # realized stop instead of a second recursion on the same transition.
    counts = defaultdict(int)
    for signals in product((-1, 1), repeat=k):
        score, last = 0, 1
        for stop, sigma in enumerate(signals, 1):
            score += last*sigma
            last = sigma
            if score <= -3:
                break
        counts[score, last, stop] += 1
    planted = F(0)
    assert set(law) == set(counts) and sum(law.values()) == 1
    for state, count in counts.items():
        score, last, stop = state
        lr = (1+d)**((stop+score)//2) * (1-d)**((stop-score)//2)
        assert F(count, 2**k) * lr == law[state]
        # Charging an unobserved all-plus suffix destroys normalization.
        planted += law[state] * (1+d)**(k-stop)
    assert planted > 1
    # Larger event than the log-increment event, tested without logs.
    event = [u for u in counts if u[0]>0 and (d*u[0])**4 > F(k,r)]
    null_tail = F(sum(counts[u] for u in event), 2**k)
    active_tail = sum(law[u] for u in event)
    assert 0 < null_tail < active_tail < F(1, 27)
    # e^(-9/4)>1/27. Using null mass without the tilt is wrong.
    print('Adaptive block tail, null and active', null_tail, active_tail)


def block_weights():
    # Group j in quartets to majorize 2^(-j/4) by 2^(-floor(j/4)).
    # Also e^(-sqrt(r/k)) <= 24 (k/r)^2 by the exponential series.
    for m in range(1, 81):
        assert sum(F(1, 2**(j // 4)) for j in range(1, m+1)) <= 7
        k = 2**m
        assert sum(24 * F(k*k, k * 2**j) for j in range(1, m+1)) <= 24 * k
    print('Dyadic weights summed in both directions.')


def pilot(root, bias, B):
    # Integer recursion for the two thresholds and capped stopping time.
    # The common denominator after k steps is den**k.
    p = (1 + bias) / 2
    num, den = p.numerator, p.denominator
    n, m = root.numerator, root.denominator
    cap = 32 * B * m**2 // n**2
    live, success, cost, mass = {0: 1}, 0, 0, 1
    for k in range(1, cap+1):
        cost = (cost + sum(live.values())) * den
        success *= den
        mass *= den
        nxt = defaultdict(int)
        for s, weight in live.items():
            for u, count in ((s+1, num), (s-1, den-num)):
                z = 4*m*n*abs(u) - 3*k*n*n
                if z >= 4*m*m*B:
                    success += count * weight
                elif z > -32*m*m and count:
                    nxt[u] += weight * count
        live = nxt
        if not live:
            break
    return F(success, mass), F(cost, mass), cap


def test_pilots():
    B = 16
    for root in (F(1), F(1, 2)):
        for sign in (-1, 1):
            for bias in (F(0), root/2, root):
                prob, cost, cap = pilot(root, sign*bias, B)
                if bias <= root/2:
                    # Finite comparisons use the rational cubic majorant.
                    x = F(B, 2)
                    assert prob <= 2/(1+x+x*x/2+x**3/6)
                    assert cost < cap/2
                else:
                    assert prob >= F(7, 8)
                    assert cost <= 4*(B+1)/(root*bias) < cap
    print('Both signs and both exits tested. Charging every cap breaks the high-bias cost.')


def quad(f, a, b):
    weights = (41, 216, 27, 272, 27, 216, 41)
    return (b-a) * sum(w*f(a+(b-a)*i/6) for i, w in enumerate(weights))/840


def dense_prior():
    lo, hi = F(1, 4), F(3, 4)
    for j in range(8):
        assert quad(lambda x: x**j, lo, hi) == (hi**(j+1)-lo**(j+1))/(j+1)

    def w(x):
        return (x-lo)**2 * (hi-x)**2

    def bit(p, x):
        return p if x else 1-p

    for d in (F(1, 16), F(1, 32), F(1, 256)):
        weight = quad(w, lo+d, hi-d)
        observed_mass = F(0)
        for x, y in product((0, 1), repeat=2):
            def image(p):
                return (1-d/2)*p+d*x/2

            def density(q):
                p = (q-d*x/2)/(1-d/2)
                h = bit(p, y)
                f = (1-d)*h + d*(x == y)
                assert abs((f-h)/(f+h)) <= 2*d
                assert min(q-lo, hi-q) >= d/2
                return w(p)*bit(p, x)*f/((1-d/2)*weight)

            observed_mass += quad(density, image(lo+d), image(hi-d))
        assert observed_mass == 1
        # If h is revealed, the supports become disjoint despite tiny d.
        assert image(F(1, 2)) != F(1, 2)
        assert (1-d/2)*observed_mass != 1
    print('Initial densities normalized. Revealing the hidden marginal would expose the shift.')


if __name__ == '__main__':
    block_test()
    block_weights()
    test_pilots()
    dense_prior()
