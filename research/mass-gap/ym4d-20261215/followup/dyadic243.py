"""Additional finite controls for the dyadic Wilson estimate. Python 3."""
from fractions import Fraction as Qf
from math import sqrt, exp


def qtimes(a, b):
    s,x,y,z = a
    t,i,j,k = b
    return (s*t-x*i-y*j-z*k, s*i+x*t+y*k-z*j,
            s*j+y*t+z*i-x*k, s*k+z*t+x*j-y*i)


def qdiff(x,y):
    return tuple(a-b for a,b in zip(x,y))


def qsum(*xs):
    return tuple(map(sum,zip(*xs)))


def qcross(a,b):
    return (0,*qtimes((0,*a[1:]),(0,*b[1:]))[1:])


identity = (1,0,0,0)
links = [(Qf(3,5),*(Qf(4,5)*int(k==i) for k in range(3))) for i in (2,1,0,1,0,2,1,2)]
fields = [(0,i%5-3,1-i,i%3) for i in range(8)]


def transport(lo,hi):
    result = identity
    for x in links[lo:hi]:
        result = qtimes(x,result)
    return result


def split_errors(lo,hi,swap=False):
    if hi-lo==1:
        return (0,0,0,0)
    mid = (lo+hi)//2
    left,right = transport(lo,mid),transport(mid,hi)
    first = qcross(qdiff(fields[mid],fields[lo]),right)
    if swap:
        left,right = right,left
    second = qcross(fields[lo],qtimes(qdiff(right,identity),qdiff(left,identity)))
    return qsum(qdiff(first,second), split_errors(lo,mid,swap),split_errors(mid,hi,swap))


total = qsum(*(qcross(a,x) for a,x in zip(fields,links)))
first = qcross(fields[0],transport(0,len(links)))
assert qdiff(total,first)==split_errors(0,len(links))
assert qdiff(total,first)!=split_errors(0,len(links),True)

# Derivatives of the two-norm ratio. Squared partials are bounded by one
# even for arbitrarily unequal positive norms.
for i in range(1,13):
    for j in range(1,13):
        a,b = Qf(i,j),Qf(j,i)
        combined = a*a*b*b/(a*a+b*b)
        assert min(a,b)**2/2<=combined<=min(a,b)**2
        assert max(a,b)**6/(a*a+b*b)**3<=1

# Direct two-by-two tilted bilinear form on a pair of sphere points,
# including opposite signs in the two test vectors.
def test_exp_tilt(beta,t):
    x = (-1,1)
    def bilinear(v,w,shift):
        return sum(v[i]*w[j]*exp(-beta*(s-r)**2/2+shift*(s-r))
                   for i,r in enumerate(x) for j,s in enumerate(x))
    missing_cost = False
    for v in [(1,-2),(1,0),(1,2),(1,-1)]:
        for w in [(0,1),(-2,1),(1,1),(2,1)]:
            norm = sqrt(bilinear(v,v,0)*bilinear(w,w,0))
            ratio = abs(bilinear(v,w,t))/norm
            assert ratio<=exp(t*t/(2*beta))+1.e-12
            missing_cost |= ratio>1.001
    return missing_cost


assert test_exp_tilt(1,2)
for n in (7,8,9):
    # At beta=2^(2n), the dyadic level count costs order n.
    beta = 2**(2*n)
    h = 2**n//n
    assert h*h*n*n<=beta
    assert (2**n)**2*n*n>beta
print("Dyadic transport order, endpoint weights, tilted Fourier and scale controls passed")
