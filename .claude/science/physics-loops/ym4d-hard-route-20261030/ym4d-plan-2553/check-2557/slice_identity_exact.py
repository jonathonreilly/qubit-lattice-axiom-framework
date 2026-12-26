#!/usr/bin/env python3
"""Exact test (Fractions) of the identity behind A's (34), row 2557 check:

    c_D = <U, V> = < (P_{D minus lambda_L} - P_D) h , (P_{D minus lambda_R} - P_D) h >

on rings with nearest-neighbour, not translation invariant, positive laws.
(34) is this identity followed by Cauchy-Schwarz.  Criterion fixed before
the run: equality in every instance.  Control: with a law that also couples
second neighbours (so that one empty cell no longer separates) the identity
must fail somewhere.  Exact finite test, never a proof step.
"""
import random, sys
from fractions import Fraction as Fr
sys.argv = [sys.argv[0], "none"] + sys.argv[1:]
src = open('spin_exact.py').read()
head = src[:src.index("if MODE in (\"all\", \"28\"):")]
exec(compile(head, 'spin_exact_head', 'exec'))
random.seed(34)


def ring2_law(N):
    """nearest and second-nearest neighbour weights: range two."""
    W1 = [[[random.randint(1, 6) for _ in range(2)] for _ in range(2)] for _ in range(N)]
    W2 = [[[random.randint(1, 6) for _ in range(2)] for _ in range(2)] for _ in range(N)]
    w = []
    for s in range(1 << N):
        t = 1
        for i in range(N):
            t *= W1[i][(s >> i) & 1][(s >> ((i + 1) % N)) & 1]
            t *= W2[i][(s >> i) & 1][(s >> ((i + 2) % N)) & 1]
        w.append(t)
    return Law(N, w)


def run(N, n, l, trials, mk):
    g = n - l
    eq = ne = 0
    for tr in range(trials):
        law = mk(N)
        h = rand_fn(law, random.sample(range(N), random.randint(2, 5)), ncomp=random.choice([1, 2]))
        for x in range(N):
            D = interval(x, n, N)
            Dm = mask(D)
            PD = law.P(Dm, h)
            U = law.sub(law.P(mask(interval(x + g, l, N)), h), PD)
            V = law.sub(law.P(mask(interval(x, l, N)), h), PD)
            JL = law.sub(law.P(Dm & ~(1 << ((x + g - 1) % N)), h), PD)
            JR = law.sub(law.P(Dm & ~(1 << ((x + l) % N)), h), PD)
            if law.ip(U, V) == law.ip(JL, JR):
                eq += 1
            else:
                ne += 1
    return eq, ne


for (N, n, l) in ((12, 8, 5), (11, 7, 4), (12, 9, 6)):
    e, f = run(N, n, l, 3, ring_law)
    print("range one, N=%d n=%d l=%d: identity holds in %d instances, fails in %d" % (N, n, l, e, f), flush=True)
e, f = run(11, 7, 4, 2, ring2_law)
print("control, range two, N=11 n=7 l=4: identity holds in %d instances, fails in %d" % (e, f))
