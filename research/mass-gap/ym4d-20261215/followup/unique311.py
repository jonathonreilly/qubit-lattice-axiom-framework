"""UD311. Exact finite checks. No Wilson numerical measurements."""
from fractions import Fraction as Q
from itertools import product

def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def tr(a):
    return sum(a[i][i] for i in range(len(a)))

def reflection():
    for vals in product(range(1,5),repeat=4):
        a = [vals[:2],vals[2:]]
        t = mul(a,list(zip(*a)))
        assert tr(mul(t,t)) <= tr(t)**2
        # Check the alternating slab formula by literal endpoint summation.
        assert tr(mul(t,t)) == sum(a[i][j]*a[k][j]*a[k][l]*a[i][l]
                                    for i,j,k,l in product(range(2),repeat=4))
    # An unsymmetrized transfer can have the opposite comparison.
    a = [[1,5],[4,1]]
    assert tr(mul(a,a)) > tr(a)**2

def pressure():
    for r,s in product([Q(1,7),Q(2,3),Q(99,100)], repeat=2):
        for t in [2,3,8]:
            # After exponentiating the pressure drop times old volume twice.
            z = 1+r**t+s**t
            z2 = 1+r**(2*t)+s**(2*t)
            assert 1 <= z*z/z2 <= z*z
    for t in range(4,129,4):
        n = 7*t//4
        for j in (t,2*t-1):
            for l in (2*j,10*j,100*j):
                assert Q(l-t,n-t)**3 <= Q(8*l,3*j)**3
        assert Q(2*n-Q(n,2),n-Q(n,2))**3 == 27
    u = Q(1,100000)
    y = 1600*u
    for i in range(7):
        assert 1600*u == y**(2**i)
        u = 1600*u*u

def mixture():
    pure = (Q(1),Q(0))
    reverse = pure[::-1]
    mixed = tuple((x+y)/2 for x,y in zip(pure,reverse))
    assert mixed == mixed[::-1] and pure != mixed
    assert all(x <= 2*y for x,y in zip(pure,mixed))
    # The identity time dynamics leaves a nondecaying covariance.
    assert mixed[0] - mixed[0]**2 == Q(1,4)

if __name__ == "__main__":
    reflection()
    pressure()
    mixture()
    print("UD311 reflected slabs, pressure, aspect and mixture controls passed")
