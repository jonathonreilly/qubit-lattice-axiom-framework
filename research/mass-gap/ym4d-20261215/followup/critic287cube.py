"""CE287, finite reflection and restricted projection algebra. Not a Wilson simulation."""
from fractions import Fraction as Q
from functools import reduce
from itertools import product

def mm(A, B):
    a,b,c,d = A
    e,f,g,h = B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def tr(A):
    return A[0]+A[3]

def layer(mask):
    # Noncommuting positive layers with a two-point aligned exponential factor.
    a = 1+(mask&1)
    b = 1+(mask>>1)
    c = 2**(int(mask&1)+int(mask>>1))
    return (256*a*a, c*a*b, c*a*b, 256*b*b)

def trace(word):
    return tr(reduce(mm, map(layer, word)))

def distance(w):
    return sum((a^b).bit_count() for a,b in zip(w,w[1:]+w[:1]))+sum(
        int(a in (1,2)) for a in w)

def count(w):
    return sum(a.bit_count() for a in w)

def reflected(w):
    k=len(w)//2
    middle=w[k:len(w)-k]
    return w[:k]+middle+w[:k][::-1], w[-k:][::-1]+middle+w[-k:]

for n in (3,4,5,6):
    strict = 0
    for word in product(range(4),repeat=n):
        a,b=reflected(word)
        assert count(a)+count(b)==2*count(word)
        assert distance(a)+distance(b)<=2*distance(word)
        if word[0]!=word[-1]:
            assert distance(a)+distance(b)<2*distance(word)
        assert trace(word)**2<=trace(a)*trace(b)
        strict+=trace(word)**2<trace(a)*trace(b)
    assert strict>0
    print("cycle, words, strict Cauchy inequalities",n,4**n,strict)

# Indefinite but entrywise strictly positive fixed slab. Both arms are PSD.
A=(1,0,0,0)
B=(25,5,5,1)
J=(1,2,2,1)
def score(a,b):
    return tr(mm(mm(a,J),b))
assert score(A,B)**2>score(A,A)*score(B,B)

# Restricted projection over two fibers, one with tiny good fraction.
w=[Q(i,10000) for i in [1,2,5997,127,3873]]
fiber=[0,0,0,1,1]
good=[1,1,0,1,1]
f=[10,11,0,3,4]
laws=[[Q(a,10),Q(10-a,10)] for a in [7,8,0,2,3]]
future=[10,3]
cost=[sum(p*(f[i]-u)**2 for p,u in zip(law,future)) for i,law in enumerate(laws)]
err=rhs=wrong=Q(0)
for label in (0,1):
    ids=[i for i in range(len(w)) if fiber[i]==label and good[i]]
    mass=sum(w[i] for i in ids)
    mu=sum(w[i]*f[i] for i in ids)/mass
    err+=sum(w[i]*(f[i]-mu)**2 for i in ids)
    wrong+=sum(w[i]*(v-mu)**2 for i,v in enumerate(f) if fiber[i]==label)
    for i,j in product(ids,repeat=2):
        overlap=sum(map(min,laws[i],laws[j]))
        assert overlap*(f[i]-f[j])**2<=2*(cost[i]+cost[j])
        rhs+=w[i]*w[j]*(cost[i]+cost[j])/(mass*overlap)
assert 0<err<=rhs
assert wrong>rhs  # extrapolating the good mean to a bad row need not work
print("restricted squared error, pair bound, extrapolated error",err,rhs,wrong)
