"""LA55. Exact Beta profile and translated survival price.
The scalar energy proxy checks only the Laplace exponent, not the 4D density.
"""
from math import exp, expm1, log, lgamma, tan


def root():
    lo, hi = .39, .6
    for _ in range(60):
        m = .5*(lo+hi)
        if tan(2*m) + 4*expm1(-m) > 0:
            hi = m
        else:
            lo = m
    return m


def logbeta(x, y):
    return lgamma(x)+lgamma(y)-lgamma(x+y)


def check():
    Y = root()
    x0 = exp(-Y)
    previous = 100
    # For dE the worked difference and wait have Beta density in x=exp(-E).
    for n in (16, 64, 1024, 65536):
        w = n/expm1(Y)
        a, b = 2*w, 2*n+2
        mode = -log((a-1)/(a+b-2))
        mean = exp(logbeta(a+1,b)-logbeta(a,b))
        var = a*b/((a+b)**2*(a+b+1))
        assert abs(mean-a/(a+b)) < 1e-8 and var < previous
        assert abs(mode-Y) < 2/n
        # Changing the wait by a factor two would shift the saddle.
        assert abs(-log((2*a-1)/(2*a+b-2))-Y) > .16
        rate = -(logbeta(a,b)-n*log(4))/(2*w)
        assert Y < rate < 3.
        print(f"N={n}  mode E={mode:.7f}  var(x)={var:.8f}  cost rate={rate:.6f}")
        previous = var
    for L in (1,4,40,400):
        lower, higher = 5*Y/8, exp(-.125)*Y
        gamma = .5*(1+(L-higher)/(L-lower))
        assert 0 < gamma < 1 and (higher-gamma*lower)/(1-gamma)>L
    assert abs(x0-mean) < 1e-4
    print("fixed-window interpolation rates and doubled-wait mutation passed")


if __name__ == '__main__':
    check()
