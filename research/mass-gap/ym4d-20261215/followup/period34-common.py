"""CP34 finite checks. No simulations or validation of the Wilson estimates."""
from fractions import Fraction as F
from itertools import product
from random import Random


def exponents():
    L, t, a = F(1,5), F(1,2), F(21,40)
    assert 4*a == F(21,10) and 3*a/2 == F(63,80)
    assert max(-1-L/2, -F(9,8), a-1-3*t/2, a-2) == -F(11,10)
    assert max(4*L-1,2*L-3*t/2,2*L+L/2-1) == -F(1,5)
    assert max(-L,4*L-1,3*L-1,4*L+L/2-1) == -F(1,10)
    for j in range(21):
        b = F(1,2)+F(j,800)
        assert -F(11,10)-2*b <= -F(21,10)
        assert b-F(21,10) <= -3*b
        if b>F(1,2):
            assert b-1-2*b > -3*b   # direct Cauchy in the mixed term fails
    print('powers and necessity of a mixed-term improvement checked')


def path_distance(origin, target):
    p = [0]*4
    ans = 1000*origin
    for bit in reversed(range(max(target).bit_length())):
        step = 1 << bit
        for axis, val in enumerate(target):
            if not (val & step):
                continue
            residual = [abs(x-origin) for x in p]
            residual[axis] = max(0,p[axis]-origin,origin-p[axis]-step)
            ans = min(ans,max(residual))
            p[axis] += step
    assert tuple(p)==target
    return ans


def paths():
    rng = Random(472867)
    cases = 0
    for b in (10,11,13,18,26):
        R = 1<<b
        center = (64*R)//3
        for d in (1<<k for k in range(b-6,b+7)):
            assert min(center%d,(-center)%d) >= d//8
        offsets = (-2*R,-R,-R//2,-1,0,1,R//2,R,2*R)
        for x in list(product(offsets,repeat=4))+[
                tuple(rng.randint(-2*R,2*R) for _ in range(4)) for _ in range(512)]:
            if max(map(abs,x)) < R//2:
                continue
            assert path_distance(center,tuple(center+a for a in x)) >= R//512
            cases += 1
        # With an unshifted grid the mark can be a vertex of an annular path.
        origin = 32*R
        assert path_distance(origin,(origin+R,origin,origin,origin)) == 0
    print(cases,'annular paths checked, aligned-seam countertest detected')


def color():
    def eps(i,j,k):
        return (i-j)*(j-k)*(k-i)//2
    for i in range(3):
        assert sum(eps(i,j,k)*(j==k) for j,k in product(range(3),repeat=2)) == 0
    assert sum(eps(0,j,k)*(j==1 and k==2)
               for j,k in product(range(3),repeat=2)) == 1
    print('scalar color covariance cancels, a nonsymmetric perturbation survives')


if __name__=='__main__':
    exponents()
    paths()
    color()
