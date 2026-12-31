"""PP305. Exact pin and dimension controls, including loss in the density dimension."""
from fractions import Fraction as Q
from itertools import product


def profile():
    # Integral epsilon, Lipschitz 1. The point size costs a dimension root.
    for d in (1, 3, 6, 9):
        a = Q(1, 31)
        # Integrate (a - norm_infinity)_+ by layers.
        eps = 2**d*a**(d+1)/(d+1)
        assert eps <= a**(d+1)*2**d
        assert eps < a*a if d > 1 else eps == a*a
        assert eps/(2*a)**d+a >= a


def sign():
    for r in (Q(2,3), Q(999,1000)):
        rows = list(product((-1,1),repeat=5))
        parity = lambda x: x[0]*x[1]*x[2]*x[3]*x[4]
        for x in rows:
            kernel = [(1+r*parity(x)*parity(y))/32 for y in rows]
            for z in product((-1,1), repeat=3):
                # The next bit is uniform after three exact previous pins.
                assert sum(t*y[3] for t,y in zip(kernel,rows) if y[:3] == z) == 0
                # The final pin changes the conditional prediction.
                assert abs(sum(16*t*y[4] for t,y in zip(kernel,rows)
                               if y[:4] == z+(1,))) == r


if __name__ == "__main__":
    profile()
    sign()
    print("PP305 finite controls passed")
