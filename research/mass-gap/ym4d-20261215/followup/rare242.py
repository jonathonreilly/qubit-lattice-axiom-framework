"""Small diagnostics for RA242. No continuum inference."""
from itertools import product
from math import exp, log, isclose


def occupation():
    # Stationary reversible two-state chain and a large rare-state amplitude.
    a, b, w = .01, .7, 9
    P = [[1-a, a], [b, 1-b]]
    pi = [b/(a+b), a/(a+b)]
    h2 = [0., 1/pi[1]]
    D = log(h2[1])
    obs, moment, shifted, unchanged = 0., 0., 0., 0.
    for path in product(range(2), repeat=w):
        p = pi[path[0]]
        for x, y in zip(path, path[1:]):
            p *= P[x][y]
        N = sum(path)
        moment += p * exp(.5*N)
        obs += p * h2[path[0]] * N/w
        shifted += p * sum(h2[x]*x for x in path)/w
        unchanged += p * h2[path[0]]*path[0]
    assert isclose(shifted, unchanged, abs_tol=1e-12)
    assert obs <= (D+log(moment))/(.5*w)
    assert obs > log(moment)/(.5*w)  # Cannot discard the entropy.
    assert moment > (pi[0]+pi[1]*exp(.5))**w  # False iid price.
    assert shifted <= 2*obs + 2*(w-1)*b


def cells():
    # Independent uniform cell average against a tilted conditional density.
    for n in (4, 10, 80):
        for d in (1e-5, .03, .4):
            p = [exp(d*i/(n-1)) for i in range(n)]
            f = [0.]*(n-1) + [n**3]
            avg = sum(f)/n
            err = abs(sum(t*(y-avg) for t, y in zip(p, f)))
            assert err <= (exp(d)-1)*(1+exp(d))*sum(t*y for t, y in zip(p, f))
            assert abs(f[0]-avg) > .5*avg  # Point sample fails.


def wait():
    for L in (2, 10, 100):
        # A tiny overlap missed at fixed time can dominate after waiting.
        ratio = lambda t: (exp(-2*(t+1))+1e-20*exp(-2*(t+1)/L)) / (
            exp(-2*t)+1e-20*exp(-2*t/L))
        assert ratio(0) < .15
        assert isclose(ratio(100), exp(-2/L), rel_tol=1e-12)
        assert ratio(100) > .35


if __name__ == "__main__":
    occupation()
    cells()
    wait()
    print("RA242 occupation, cell and hidden-wait controls passed")
