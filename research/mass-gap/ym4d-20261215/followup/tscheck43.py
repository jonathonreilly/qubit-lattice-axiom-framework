"""SC43 finite identities and controls, without a Wilson sampling inference."""
from fractions import Fraction as Fr
from itertools import product
from math import ceil, exp, factorial, log, pi, sqrt


def exercise_nodes():
    for p in [1, 2, 3, 8, 16, 32]:
        scale = ceil(256*(1+log(p))**2)
        nodes = [scale*j*j for j in range(p+1)]
        coeffs = []
        for j, v in enumerate(nodes):
            c = Fr(1)
            for w in nodes:
                if w != v:
                    c *= Fr(1-w, v-w)
            if j:
                assert abs(c) <= Fr(2*factorial(p)**2,
                                    v*factorial(p-j)*factorial(p+j))
            else:
                assert 0 <= c <= 1
            coeffs.append(c)
        # Check all moments of the interpolation remainder, including mass.
        for k in range(p+1):
            assert sum(c*d**k for c, d in zip(coeffs, nodes)) == 1
        assert sum(c*d**(p+1) for c, d in zip(coeffs, nodes)) != 1
        factor = sum(float(abs(c))*sqrt(d) for c, d in zip(coeffs, nodes))
        assert factor <= 2*(1+log(p))/sqrt(scale) < .5
        # Without the near-origin node the same weighted step need not shrink.
        if p == 1:
            assert sqrt(nodes[1]) > 1
        print(f"order {p:2d}, exact moments 0..{p}, contraction {factor:.7f}")


def exercise_diagonal():
    for p in [1, 2, 5, 12, 32]:
        nodes = [1+j*j for j in range(p+1)]
        coeffs = []
        for j, v in enumerate(nodes):
            c = Fr(1)
            for w in nodes:
                if w != v:
                    c *= Fr(w, w-v)
            coeffs.append(c)
            assert abs(c) <= 2*exp(2)/max(1, j**2)
        assert sum(coeffs) == 1 and sum(map(abs, coeffs)) <= 5*exp(2)
        for k in range(1, p+1):
            assert sum(c*d**k for c, d in zip(coeffs, nodes)) == 0
        assert 5*exp(2-6) < .5
        # Evaluate the normalized remainder on the analytic test (1-z)^(-1)
        # at radius ratio 1/8. Its degree-l coefficients are all one.
        val = 1-sum(c/(1-Fr(d, 8*nodes[-1]))
                    for c, d in zip(coeffs, nodes))
        assert 0 < abs(val)/(1+sum(map(abs,coeffs))) <= Fr(1, 4**p)
    for t, x in product((Fr(i, 16) for i in range(17)),
                        (Fr(i, 16) for i in range(-16, 17))):
        dist2 = 1 + t*t - 2*t*x
        assert (1-t)**2 <= dist2 and 2*(1-x) <= 4*dist2
    print("diagonal moments through degree 32, 561 time and phase cases")


def exercise_threshold_and_selection():
    # Exact threshold integrations. Each gap between the sorted readings
    # represents an interval of thresholds with fixed binary records.
    grid = [Fr(i, 8) for i in range(-8, 9)]
    for x, y in product(grid, repeat=2):
        p = sum((b-a)/2 for a, b in zip(grid, grid[1:])
                if (x > (a+b)/2) != (y > (a+b)/2))
        assert 2*p == abs(x-y) and (x-y)**2 <= 4*p
    for sign in (-1, 1):
        assert sum(Fr(1 + sign*s, 2) for s in (-1, 1)) == 1
    adaptive = sum(Fr(1+s*s, 2) for s in (-1, 1))
    assert adaptive == 2
    print("289 threshold pairs, fixed factor 1, adaptive factor", adaptive)


def exercise_rates():
    # Physical powers of T. The last column of the low-lag split uses
    # no independence, only Cauchy and the stationary norm estimate.
    pitch, count, time = Fr(1, 2), Fr(1, 4), Fr(3, 4)
    spatial_gain = min(pitch/2, (1-pitch)/2, count)
    assert pitch+count == time
    assert spatial_gain+time == 1
    assert 2*count == (time+spatial_gain)/2
    assert 2*count > time/2  # the raw diagonal estimate would fail
    log_m, log_var = -Fr(3, 2), Fr(4)
    assert 2*log_m + log_var/2+1 == 0
    run = Fr(2, 3)*count
    assert run == Fr(1, 6)
    assert run == 1-Fr(5, 6) == 2*(Fr(5, 6)-time)
    assert run/(1+run) == Fr(1, 7)
    assert count/(1+count) == Fr(1, 5)
    print("time and spatial gains", time, spatial_gain,
          "rate", run, "heat thresholds", run/(1+run), count/(1+count))


def exercise_controls():
    for side in (10**4, 10**6, 10**8):
        tau = 10*log(side)
        extent = int(side/(12*tau))
        assert extent > 0 and 2*pi*sqrt(3)*extent*tau/side < 1
        massless = ((2*extent+1)**3-1)*(-log(1-exp(-1)))
        long_two = 1+exp(-1/(2*side))
        assert 2-1/side < long_two < 2
        print(f"L={side}, massless log heat lower/L {massless/side:.7g}, "
              f"hidden long heat {long_two:.10f}")


if __name__ == "__main__":
    exercise_nodes()
    exercise_diagonal()
    exercise_threshold_and_selection()
    exercise_rates()
    exercise_controls()
