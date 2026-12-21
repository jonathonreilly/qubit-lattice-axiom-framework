"""SC138. Exact constants for extending a neutral cube. No Wilson input is tested."""
from fractions import Fraction as Q
from math import factorial

N = 2**17
r, s = Q(3499,100000), Q(7,200)
assert s - Q(1,4*N) >= r and 86*r >= 3
def lower(x):
    return sum(x**i/factorial(i) for i in range(15))
def upper(x):
    assert 0 <= x < 1
    return lower(x) + x**15/factorial(15)/(1-x)

p, j = Q(1,4), 1
for k,h,L,c in [(1,'.25','1.61','.4'), (2,'.16','1.536','.292'), (3,'.158','1.536','.292')]:
    h,L,c = map(Q,(h,L,c))
    assert p**k <= h**j and lower(L) > 4*(1+h)
    assert (1+h)*upper(2*s*L/(1-Q(k,N)))-1 < c
    j,p = k,c

for k,h,a,c in [(40,'8e-8','.047','.00255'),(100,'3.4e-7','.11','.015'),
                (320,'2.5e-6','.34','.2')]:
    h,a,c = map(Q,(h,a,c))
    w = Q(k,N)
    assert p**k <= h**j
    assert lower(Q(3,2)*(1-w)) > 4*(1+h)
    B = 1/(1-Q(3,2)*w)
    f = B*(2*h+s*w*a/(1-w))
    assert r*r*a*a/4 > f and s*a < 1
    bound = 85*B*h + f*sum((85-i)/(1-s*a)**i for i in range(1,85))
    assert bound < c
    print("time multiple", k, "verified excess below", c)
    j,p = k,c

assert j % 8 == 0 and j*32 <= N and p < Q(1,4)
assert Q(5,16*j) * 2**18 == 256
# A slow neutral level by itself defeats the premise, even with tiny overlap.
assert 1-Q(16,N) > Q(1,4)
print("G4 aspect and rate passed")

# Shorter schedule, retaining the linear term from the top exponential.
p, j = Q(1,4), 1
for k,h,L,c in [(1,'.25','1.6095','.39908'), (2,'.15927','1.5341','.2907'), (3,'.15674','1.532','.288')]:
    h,L,c = map(Q,(h,L,c))
    assert p**k <= h**j and lower(L) > 4*(1+h)
    assert (1+h)*upper(2*s*L/(1-Q(k,N)))-1 < c
    j,p = k,c

for k,h,a,c in [(39,'9.38e-8','.046','.00251'), (97,'3.409e-7','.098','.01277'),
                (256,'1.0044e-5','.324','.217')]:
    h,a,c = map(Q,(h,a,c))
    w = Q(k,N)
    assert p**k <= h**j
    assert lower(Q(3,2)*(1-w)) > 4*(1+h)
    B = 1/(1-Q(3,2)*w)
    f = B*(2*h+s*w*a/(1-w))
    assert (1+a)*r*r*a*a/4 > f and s*a < 1
    bound = 85*B*h + f*sum((85-i)/(1-s*a)**i for i in range(1,85))
    assert bound < c
    print("time multiple", k, "verified excess below", c)
    j,p = k,c

assert j % 8 == 0 and j*32 <= N and p < Q(1,4)
assert Q(5,16*j) * 2**18 == 320
# A slow neutral level by itself defeats the premise, even with tiny overlap.
assert 1-Q(16,N) > Q(1,4)
print("G4 aspect and rate passed")
