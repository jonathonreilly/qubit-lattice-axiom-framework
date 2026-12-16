"""Finite algebra and asymptotic cost checks for the BW33 working estimates."""
from fractions import Fraction as F
from math import factorial, log, sin, pi


def assigned():
    for n in (96, 283, 983):
        for h in range(1, 9):
            r = n // (4*h)
            groups = [range(4*i*r, (4*i+1)*r) for i in range(h)]
            for i, xs in enumerate(groups):
                for x in xs:
                    assert sum((1+abs(x-y))**-2 for y in xs) <= 3
                    for j, ys in enumerate(groups):
                        if i != j:
                            assert min(min(abs(x-y), n-abs(x-y)) for y in ys) >= 3*r
                for b in range(1, r+1):
                    assert len(set(xs) & set(range(0, n-b+1, b))) >= r//b
    for h in (4, 8, 12, 24):
        price = sum(log(k) for k in range(1,h+1))
        assert abs(price - log(factorial(h))) < 1e-12
    assert factorial(24) > 4**24
    print("assigned interval separations, sparse count and a per-axis row bound")


def scale():
    q, k = 12, 73
    d0 = 4+2*k
    nu = 2*d0+6*q
    assert 4*d0 > nu
    # Cost in units epsilon*log(lambda), at the allowed endpoint h*nu*log(T).
    assert -F(1,8)+F(1,64) == -F(7,64)
    assert -F(1,8)+F(1,4) > 0
    # An envelope with the stated joint tail. Sparse spacing is needed.
    for t in (2, 8, 32, 128):
        def ratio(b):
            return sum(F(t,t+b*j)**8 for j in range(1, 7*t))
        assert ratio(t) < F(1,100)
    assert ratio(1) > 1
    # Frequency placement after the twofold convolution.
    for k in (2, 6, 21):
        a = pi/k
        assert abs(sin((a-a)/2)) == 0 and sin(a/2)**4 > 0
        assert abs(sin((a+0)/2)) > 0 and sin(a/2)*sin(0) == 0
    print("power budget, fixed spacing failure and total momentum stencil")


def tilt():
    nu = 8+4*73+72
    for h in (1, 3, 9):
        shape, tau = nu*h, nu
        for p in (0, 1, 2, 3):
            # Integrate by parts recursively from the shape-one integral.
            integral = F(1,tau+p)
            for r in range(1,shape):
                integral *= F(r,tau+p)
            ratio = integral*tau**shape/factorial(shape-1)
            assert ratio == F(tau,tau+p)**shape
        # The h-th root of the two tilted bounds, in the interval (.7,1.3).
        eta = tau/10
        assert eta*.7 - nu*log(1+eta/tau) < -1
        assert -eta*1.3 - nu*log(1-eta/tau) < -1
    print("exact tilted moments and opposite signs for the two tail bounds")


if __name__ == "__main__":
    assigned()
    scale()
    tilt()
