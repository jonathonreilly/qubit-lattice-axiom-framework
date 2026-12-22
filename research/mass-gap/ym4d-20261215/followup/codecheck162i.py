"""Compare direct tiny transition powers and noisy-code identities."""
import math
import os
import resource
from itertools import product

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def main():
    n, eta, q = 8, 1/64, 1/64
    words = np.array(list(product((0, 1), repeat=n)))
    # Two repetition words on disjoint halves. The small example has dual distance two.
    code = np.repeat(np.array(list(product((0, 1), repeat=2))), n//2, axis=1)
    dist = np.sum(words[:, None] != code[None, :], axis=2)
    nu = np.mean(eta**dist*(1-eta)**(n-dist), axis=1)
    uniform = np.full(len(words), 2.**-n)
    dual = np.all(words @ code.T % 2 == 0, axis=1)
    biases = (1.-2*(words @ words.T % 2)) @ nu
    assert np.max(abs(biases-dual*(1-2*eta)**words.sum(axis=1))) < 2e-14
    assert np.min(words[dual][1:].sum(axis=1)) == 2
    p = 2.**(-n/8)
    pi = (1-p)*uniform+p*nu
    posterior = p*nu/pi
    f = (posterior-p)/math.sqrt(p*(1-p))
    d = pi @ (f*f)
    lam = q**(1/n)
    transition = ((1-lam)*pi + lam*(posterior[:, None]*nu
                                    + (1-posterior[:, None])*uniform))
    event = dist.min(axis=1) <= n/16
    mass = pi @ event
    for j in [1, 2, 3]:
        power = np.linalg.matrix_power(transition, n*j)
        direct = (pi*event) @ power @ event/mass
        prediction = (mass + lam**(n*j)*d**(n*j-1)
                      * ((nu @ event-mass)**2*p/(1-p))/mass)
        assert abs(direct-prediction) < 1e-12
        print("tiny chain lag", j, "return", direct, "error", abs(direct-prediction))
    mixed = np.sum(uniform*nu/pi)
    for source, target in product((0, 1, 15, 85), repeat=2):
        bridge = transition[source]*transition[:, target]
        bridge /= bridge.sum()
        a, b = (1-lam)*p + lam*posterior[[source, target]]
        first = (1-a)*(1-b)/(1-p)
        second = a*b/p
        approx = (first*uniform+second*nu)/(first+second)
        upper = mixed*(p*first+(1-p)*second+a*(1-b)+b*(1-a))/(first+second)
        assert np.sum(abs(bridge-approx))/2 <= upper+1e-13
        cube = bridge.reshape((2,)*n)
        for i in range(n):
            assert np.max(cube/np.flip(cube, axis=i)) <= 63**3 + 1e-8
    # Integer powers for the two distinct entropy comparisons in the large construction.
    assert 128**128 < 2**32 * 127**127
    assert 16**16 < 2**10 * 15**15
    print("verified all characters and 16 bridges, entropy tests passed")
    print("peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__ == "__main__":
    main()
