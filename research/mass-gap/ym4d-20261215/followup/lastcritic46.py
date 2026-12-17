"""JC46 finite controls. No Wilson samples or fitted estimates."""
from fractions import Fraction as Q
from math import exp, floor, log


def phi(x, m):
    # sigma=3/16. The point at zero includes the initial summand 0^0=1.
    j = 3*m//16
    avg = sum(x**(k/m) for k in range(j+1))/(j+1)
    return x**4*(1-x)**2*avg**2


def first_root(value, m):
    # For these test values the strictly increasing branch extends past .6.
    lo, hi = 0., .6
    assert phi(lo, m) <= value < phi(hi, m)
    for _ in range(61):
        mid = (lo+hi)/2
        if phi(mid, m) < value:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


for m in (4, 16, 64, 256):
    xs = [i/100 for i in range(101)]
    ys = [phi(x,m) for x in xs]
    peak = max(range(len(ys)), key=ys.__getitem__)
    for T in (5, 5+2/m, 13):
        slopes = [(ys[k+1]-ys[k])/(xs[k+1]**T-xs[k]**T)
                  for k in range(len(xs)-1)]
        # The increasing segment followed by the horizontal cap.
        assert all(u >= v for u,v in zip(slopes[:peak], slopes[1:peak]+[0]))
        assert slopes[-1] > slopes[-2]  # unmodified function fails
        for left,right in ((0.,.65),(.3,.71),(.42,1.),(.48,.48)):
            mean = .75*phi(left,m)+.25*phi(right,m)
            xi = first_root(mean,m)
            assert xi**T <= (.75*left**T+.25*right**T)*(1+1e-12)
            if left == right:
                assert abs(xi-left)<1e-14
    print('m, grid peak and first root at 0.004',m,xs[peak],
          format(first_root(.004,m),'.9f'))
print('finite slopes, failed uncapped concavity and two-atom tests passed')

for m in (2,4,8):
    assert all((1-sign**m)**2 == 0 for sign in (1,-1))
assert (1-(-1)**3)**2 == 4
for t in (Q(1,10),Q(9,10),Q(999,1000)):
    for weights in ([t], [t,t/3], [t,t,t/5,t/6]):
        H = 1+t+sum(weights)
        p = (1+t*t+sum(x*x for x in weights))/H**2
        W = H-1-t
        assert W >= (H-1)/2
        assert (1-t)**2 >= (2*p-1)*H**2+2*W+W**2
print('even-stride signs, odd-stride counterexample and tied removal passed')

# Work in log units. At the boundary powers b=1 and b=2 the scaled
# costs stay of constant order. One more log gives growth in each case.
for a,k in ((6,1),(9,2)):
    for b in (k,k+1):
        costs=[]
        for m,ell in ((16,20.),(64,80.),(256,320.)):
            r = -log(first_root(.004,m))
            T = 2*floor(m*(a*ell-b*log(ell))/(2*r))/m
            cost = exp(a*ell-r*T)/T**k
            expected = ell**b/T**k
            assert 1-1e-12 <= cost/expected <= exp(2*r/m)+1e-12
            costs.append(cost)
        if b == k:
            assert max(costs) < 1.5*min(costs)
        else:
            assert costs[-1] > 8*costs[0]
        print('critical power, log correction and costs',a,b,
              *(format(x,'.6g') for x in costs))
