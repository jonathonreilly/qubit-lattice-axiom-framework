"""FM217 finite diagnostics. Run with python3 -I feedback217.py."""
from fractions import Fraction as F
from itertools import product
from math import sin, cos, log, sqrt


def conditional_choice():
    xmass = [F(1, 4), F(3, 4)]
    p = [[F(1, 8), F(7, 8)], [F(2, 3), F(1, 3)]]
    f2 = [F(4), F(1)]
    yscore = [[F(7), -F(1)], [F(1), -F(2)]]
    m = sum(xmass[x]*p[x][z]*f2[z] for x,z in product(range(2), repeat=2))
    law = {(x,y,z): xmass[x]*p[x][y]*p[x][z]*f2[z]/m
           for x,y,z in product(range(2), repeat=3)}
    assert sum(law.values()) == 1
    for x in range(2):
        tilted = sum(p[x][z]*f2[z] for z in range(2))
        for z in range(2):
            assert sum(law[x,y,z] for y in range(2)) == xmass[x]*p[x][z]*f2[z]/m
            assert sum(law[x,y,z]*yscore[x][y] for y in range(2)) == 0
            assert p[x][z]*f2[z]/tilted != p[x][z]
    assert sum(v*yscore[x][y]*(-1)**y for (x,y,z),v in law.items()) != 0


def jacobian():
    # A compact commuting circle control. v(x)=sin x, L=cos x.
    for n in [1, 5, 21]:
        for step in [-0.5, -0.11, 0.3, 0.5]:
            x = [i/n for i in range(n)]
            k2 = sum(cos(a)**2 for a in x)/n
            real = sum(log(1+step*cos(a)/sqrt(n)) for a in x)
            trace = step*sum(cos(a) for a in x)/sqrt(n)
            assert real >= trace - step*step*k2 - 1e-12
            if step < 0 and n == 21:
                assert real < -step*step*k2
    # Ad(e^{tv}) rotates imaginary quaternions by twice the angle.
    for t in [0.01, 0.21, -0.47]:
        assert abs(2*((cos(2*t)-1)**2 + sin(2*t)**2)-8*sin(t)**2) < 1e-12
        assert 8*sin(t)**2 <= 8*t*t


def binary():
    for a in range(2, 21):
        p = F(a, a+1)
        delta = 2*p-1
        w = p*(1-p)
        # b=log(a). The exact square of sinh(b/2) is (a-1)^2/(4a).
        s2 = F((a-1)**2, 4*a)
        assert delta**2 == 4*s2*w > 2*s2*w
        assert 2*(1-p) == 1-delta
        assert (1+a)*2*(1-p) == 2


if __name__ == "__main__":
    conditional_choice()
    jacobian()
    binary()
    print("FM217 conditional, Jacobian and likelihood controls passed")
