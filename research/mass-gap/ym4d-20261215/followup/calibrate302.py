"""PC302. Exact projection and calibration controls."""
from fractions import Fraction as F
from itertools import product


def run():
    # Noncommuting rank-one projection vs diagonal A.
    for x,y in product((F(1), F(2,3), F(1,20)), repeat=2):
        z = x+y
        for a in (F(0), F(9,25), F(1,2), F(1)):
            L = a*x+(1-a)*y
            other = (1-a)*x+a*y
            # Next column sampled on coordinate axes with probabilities x/z,y/z.
            mean = (x*a+y*(1-a))/z
            assert mean == L/z
            drift = (x*(a<1)+y*(a>0))*other/z
            assert drift >= other**2/z >= (x*x+y*y-2*L)/z
            # Replacing the projection inequality by equality fails in general.
            if 0<a<1:
                assert drift > other**2/z
    alpha = F(1,100)
    for g in range(1,50):
        for sign in (-1,1):
            ratio = 1+sign*alpha/(2*g)
            assert 1-alpha <= ratio**(-g) <= 1+alpha
    for k in range(32,201):
        assert F(8*k*k,2**(k-2)) <= alpha
        assert F(2*k*k+1,4*k*k) < 1
    print("PC302 projection drift, scale and omission checks passed")


if __name__ == "__main__":
    run()
