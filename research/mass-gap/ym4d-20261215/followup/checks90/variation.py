"""Compare AV90 pair integrals against finite entropy polynomials."""
from math import fsum, comb
import os
import sys
from controls import h, bits, info, label, peak, probability, sites, subsets


def integrated(mask, pool, q):
    # Expand the integrand u^a (1-u)^b in ordinary powers.
    a = mask.bit_count()
    b = pool.bit_count()-a
    return fsum((-1)**j*comb(b, j)*q**(a+j+1)/(a+j+1) for j in range(b+1))


def test(q, extra):
    tail = sites ^ 1
    rates = dict.fromkeys(bits(sites), q)
    delta = fsum(probability(d, tail, rates)*(h((sites ^ d) | extra)-h((tail ^ d) | extra))
                 for d in subsets(tail)) - (h(sites | extra)-h(tail | extra))
    signed = absolute = negative = clean = 0.
    for j in bits(tail):
        pool = tail ^ j
        c = info(1, j, pool)
        clean += q*c
        terms = [(integrated(d, pool, q), info(1, j, (pool ^ d) | extra)-c)
                 for d in subsets(pool)]
        assert abs(fsum(w for w, _ in terms)-q) < 2e-14
        signed += fsum(w*d for w, d in terms)
        # Absolute values before mask averaging also give an upper bound.
        absolute += fsum(w*abs(d) for w, d in terms)
        negative += fsum(w*max(0., -d) for w, d in terms)
    assert abs(delta-clean-signed) < 3e-14
    assert abs(delta-clean+2*negative-absolute) < 3e-14
    assert absolute > abs(signed)+1e-7
    print(f"q={q:g} label={int(bool(extra))} change {delta:.9f}"
          f" signed {signed:.9f} absolute {absolute:.9f} negative {negative:.9f}")


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "nice", os.getpriority(os.PRIO_PROCESS, 0))
    for duration in (0.01, 0.25, 0.5):
        test(duration, 0)
        test(duration, label)
    print("finite controls passed")
    print("resident bytes", peak(), file=sys.stderr)
