"""EL79. Enumerate noisy observations of a stationary reversible two-state chain."""

from collections import defaultdict
from itertools import product
from math import exp, fsum, log, sqrt
import os
import resource
import sys


def close(x, y):
    assert abs(x-y) < 4e-11, (x, y)


def project(law, key):
    result = defaultdict(float)
    for seq, mass in law.items():
        result[key(seq)] += mass
    return dict(result)


def joint(length):
    """Visible paths computed by summing over every hidden path."""
    out = defaultdict(float)
    letters = (0, 1)
    for hidden in product(letters, repeat=length):
        base = (0.6, 0.4)[hidden[0]]
        for x, y in zip(hidden, hidden[1:]):
            base *= ((0.84, 0.16), (0.24, 0.76))[x][y]
        for obs in product(letters, repeat=length):
            mass = base
            for x, y in zip(hidden, obs):
                mass *= ((0.85, 0.15), (0.09, 0.91))[x][y]
            out[obs] += mass
    close(fsum(out.values()), 1)
    return dict(out)


def divergence(p, q):
    return fsum(v * log(v/q[x]) for x, v in p.items())


def check(j, k):
    # Open reference is the Markov chain with the visible one-step law.
    complete = joint(j+3)
    main = project(complete, lambda x: x[:j+1])
    short = project(main, lambda x: x[:k+1])
    pair = project(main, lambda x: (x[0], x[-1]))
    cut = project(complete, lambda x: (x[0], x[j], x[j+1:]))
    middle = project(complete, lambda x: x[j:])
    pi = project(complete, lambda x: x[0])
    first = project(main, lambda x: x[:2])
    step = {xy: v/pi[xy[0]] for xy, v in first.items()}

    def weight(x):
        mass = pi[x[0]]
        for u, v in zip(x, x[1:]):
            mass *= step[u, v]
        return mass

    def reference(n):
        return {x: weight(x) for x in product((0, 1), repeat=n)}

    q_open = reference(j+1)
    q_last = project(q_open, lambda x: (x[0], x[-1]))
    amplitudes = {xy: prob/sqrt(pi[xy[0]]*pi[xy[1]]) for xy, prob in q_last.items()}
    heat = fsum(a*a for a in amplitudes.values())
    for (x, y), p in pair.items():
        i = log(p/(pi[x]*pi[y]))
        d = log(p*heat/amplitudes[x, y]**2)
        close(i+d, log(heat)+2*log(p/q_last[x, y]))

    # Include the common two-symbol future. Conditional bridges are sampled
    # under the full hidden model, with no Markov assumption on the readings.
    extra = project(complete, lambda x: (x[0], x[j], x[j+1:], x[1:k+1]))
    observed = project(main, lambda x: (x[0], x[j], x[1:k+1]))
    p_trial, q_trial = {}, {}
    correction = 0.
    for path, p in complete.items():
        arm, future = path[:j+1], path[j+1:]
        x, y = arm[0], arm[-1]
        future_given_y = middle[path[j:]]/pi[y]
        for (a, b, u, prefix), charge in extra.items():
            if (a, b, u) != (x, y, future):
                continue
            other = (x,)+prefix
            key = prefix[::-1]+path
            trial = p * charge/cut[x, y, u]
            ref = weight(prefix[::-1]+arm) * future_given_y
            if k == j:
                ref /= pi[y]*heat
                target = log(pair[x, y]*heat/amplitudes[x, y]**2)
            else:
                target = log(observed[x, y, prefix]*pi[x]/(pair[x, y]*short[other]))
                logs = (log(main[arm]/weight(arm)), log(short[other]/weight(other)),
                        log(p/(main[arm]*future_given_y)),
                        log(charge*pair[x, y]/(cut[x, y, u]*observed[x, y, prefix])))
                close(log(trial/ref)-target, fsum(logs))
            p_trial[key], q_trial[key] = trial, ref
            correction += trial*(log(trial/ref)-target)
    close(fsum(p_trial.values()), 1)
    close(fsum(q_trial.values()), 1)
    stop = divergence(complete, reference(j+3))
    assert 1e-5 < correction <= 4*stop
    # Resolve every conditional price separately.
    extra_info = fsum(p*log(p*pi[x[j]]/(main[x[:j+1]]*middle[x[j:]]))
                      for x, p in complete.items())
    assert 1e-6 < extra_info <= stop
    if k == j:
        pair_extra = fsum(p*log(p*pi[y]/(pair[x, y]*middle[(y,)+u]))
                          for (x, y, u), p in cut.items())
        bridge_cost = divergence(main, q_open)-divergence(pair, q_last)
        close(correction, 2*extra_info-pair_extra+2*bridge_cost)
    else:
        prefix_extra = fsum(p*log(p*pair[x, y]/(cut[x, y, u]*observed[x, y, z]))
                            for (x, y, u, z), p in extra.items())
        close(correction, divergence(main, q_open)+divergence(short, reference(k+1))
              + extra_info+prefix_extra)
        # A positive error in (5) would be lost by assuming visible Markovity.
        last = project(main, lambda x: (x[k], x[j]))
        e = 0.
        for (x, y, z), p in observed.items():
            term = log(p*pi[z[-1]]/(short[(x,)+z]*last[z[-1], y]))
            close(log(p/(short[(x,)+z]*pi[y]))-term,
                  log(last[z[-1], y]/(pi[z[-1]]*pi[y])))
            e += p*term
        budget = divergence(main, q_open)
        if j == 2 and k == 1:
            close(e, budget)
            print("Three-symbol identity, error %.17g budget %.17g" % (e, budget))
        assert 1e-6 < e <= budget+4e-11, (j, k, e, budget)
    # A normalized tilted test. Swapping a single interior variable preserves
    # counting measure and the future weight because Y does not move.
    def flip(x):
        return x[:k]+(1-x[k],)+x[k+1:]

    tests = {x: log(q_trial[flip(x)]/q_trial[x]) for x in q_trial}
    close(fsum(q_trial[x]*exp(t) for x, t in tests.items()), 1)
    for u in (0.1, 0.5, 1., 2.):
        bad = fsum(p for x, p in p_trial.items() if log(p/q_trial[x]) < tests[x]-u)
        assert bad <= exp(-u)
    print("j", j, "k", k, "paths", len(p_trial),
          "mean correction %.9f shared future %.9f" % (correction, extra_info))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    for lag in (2, 3, 4):
        for depth in range(1, lag+1):
            check(lag, depth)
    print("nice", os.getpriority(os.PRIO_PROCESS, 0),
          "ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
