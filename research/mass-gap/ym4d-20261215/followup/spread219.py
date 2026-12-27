"""DA219. Finite heat polynomials and the adjacent-column covariance."""
from fractions import Fraction as F
from itertools import product


def check():
    values = []
    for z in product((0, -2), repeat=4):
        q = sum(x*x for x in z)
        if q == 0:
            continue
        # Projection formula tested by the energy and overlap independently.
        v = (z[1], -z[0], 0, 0)
        p = F(z[0]**2+z[1]**2, q)
        values.append((1+z[1], p))
        a = F(0)
        for n in range(1, 9):
            a += (1-F(q, 16))**(n-1)/16
            overlap = a*sum(x*x for x in v)
            energy = a*a*sum((z[i]*v[j]-z[j]*v[i])**2
                             for i in range(4) for j in range(i+1, 4))
            assert p-2*overlap+energy == p*(1-F(q, 16))**(2*n)
    c = sum(s*v for s, v in values)/16
    assert c < 0
    print("120 energy checks, adjacent-column entry", c)
    print("Excess joint square moment from three colors", 6*c*c)

    # Conditional frame rotations at two sites annihilate the vector
    # cross term. They preserve every length and hence the joint square.
    for n in [1, 2, 10, 50]:
        w = [F(1, n)]*n
        assert sum(t*t for t in w) == max(w)*sum(w)
    print("Fourth weight bound sharp on equal columns")


if __name__ == "__main__":
    check()
