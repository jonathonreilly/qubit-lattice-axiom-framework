"""IR306. Exhaustive adaptive transcripts and an independently summed grid."""
from fractions import Fraction as F
from itertools import product
from math import fsum, log

# A complete strictly positive law. X and Y are the two pairs of bits.
paths = list(product(range(2), repeat=4))
counts = {z: 1 + (3*z[0] + 5*z[2] + 7*(z[0]^z[1]^z[3]) +
                      13*(z[0]*z[2] + z[1]*z[3])) for z in paths}
P = {z: F(c, sum(counts.values())) for z,c in counts.items()}
f = {z: F(2*z[0]-z[1], 2) for z in paths}
def masses(keys):
    d = {}
    for z,w in P.items():
        k = tuple(z[i] for i in keys)
        d[k] = d.get(k, 0) + w
    return d
def entropy(keys):
    return -fsum(float(w)*log(float(w)) for w in masses(keys).values())
terms = []
for i,j in product((0,1), (2,3)):
    h = [*range(i), *range(2,j)]
    terms.append(entropy(h+[i])+entropy(h+[j])-entropy(h)-entropy(h+[i,j]))
xlaw, ylaw = masses([0,1]), masses([2,3])
mi = fsum(float(p)*log(float(p/(xlaw[z[:2]]*ylaw[z[2:]]))) for z,p in P.items())
assert min(terms)>0 and abs(mi-fsum(terms))<1e-12
assert abs(mi-fsum(terms[1:]))>1e-6

def mean(nodes):
    w = sum(P[z] for z in nodes)
    return sum(P[z]*f[z] for z in nodes)/w
# Evaluate the actual increment costs by conditioning on the tree nodes.
# At branch questions, the actor is determined by previous answers alone.
def reveal(nodes, left, history, bill):
    if not left:
        assert len(nodes)==1
        return [(nodes[0], bill)]
    j = left[(sum(history)+len(history))%len(left)]
    ans = []
    for bit in range(2):
        children = [z for z in nodes if z[j] == bit]
        cost = (mean(children)-mean(nodes))**2 if j>=2 else F(0)
        ans += reveal(children, [r for r in left if r!=j], history+[bit], bill+cost)
    return ans
for first in range(4):
    left = [first] + [x for x in range(4) if x != first]
    answers = reveal(paths, left, [], F(0))
    assert len(answers)==len(P)
    eu = sum(P[z]*u for z,u in answers)
    assert 0 < eu < 4*mi
    assert sum(P[z]*u*u for z,u in answers) <= 6*eu

# The dyadic profile for t<=1, evaluated by two separate formulas.
def profile(t):
    return 1-F(3,4)*t+F(1,3)*t*t-F(1,16)*t**3
def integrated(t):
    return sum(c*t**k/(4*(k+1)) for k,c in enumerate((4,-6,4,-1)))
for t in (F(1), F(3,7), F(0)):
    assert profile(t)==integrated(t)
    w = [profile(t/2**k)-integrated(t/2**(k-1)) for k in range(1,41)]
    assert min(w)>=0 and sum(w)==profile(t/2**40)-profile(t)
# Disclosure of all but one fair sign is independent of source parity.
for h in (F(0), F(2,3), F(999,1000), F(1)):
    channel = {(x,a,b): (1+h*x*a*b)/8 for x,a,b in product((-1,1),repeat=3)}
    assert sum(channel.values())==1
    assert all(sum(x*p for (x,a,b),p in channel.items() if a==i)==0 for i in (-1,1))
    gain = F(0)
    for i,j in product((-1,1),repeat=2):
        m = sum(x*p for (x,a,b),p in channel.items() if (a,b)==(i,j))
        gain += m*m/F(1,4)
    assert gain==h*h
print("IR306: grid and direct information", fsum(terms), mi)
print("Adaptive energies, second moments, normalized profile and final sign agree")
