"""MC46 exact finite controls. No probability estimate is inferred."""
from fractions import Fraction as F
from itertools import product

b, z, i, c = F(4999, 5000), F(1, 5000), F(1, 50), F(23, 20)
p = F(251, 200)
n, t = p-b, b*4/5
e = z+i+b/2-1
assert n > i and b+i < c < F(31, 25)
costs = {'collision': n+4*i+2*e, 'fine': 4*n+e+t/2-1,
         'coarse': 4*n+e+2*b-2*t-1, 'prefix': 4*n+e+2*i-1,
         'A1': 2*(p-c)+z+n+b/2-1, 'A2': 5*n/2+c-b-1,
         'A3/I': z+2*n+b/2-1-i, 'A4': 7*n/2-1,
         'A5': 3*n-1, 'reversed': 5*n/2+i-1,
         'frame': z+n+p/2-1}
assert max(costs.values()) < 0
assert 2*n+e > 0 and z+2*n+b/2-1 > 0
for k, v in costs.items():
    print(k, v)
print('absolute and unshortened', 2*n+e, z+2*n+b/2-1)
# Sum over child levels. Exact #parents times links per parent using the
# same 4D dyadic split, normalized by full weights in the parent packet.
m, limit = 256, 16
count = F(0)
for j in range(4, 8):
    d = 2**j
    links = sum(sum(bits)*d for bits in product([0,1], repeat=4))
    count += (m//(2*d))**4 * links * F(d*d, m*m) / d
assert count == 2*sum((m//d)**2 for d in (16,32,64,128))
assert count < 3*(m//limit)**2
print('coarse cost before lambda', count)
# Conditional independent site copies, checking coincident-rail doubling.
q = [(F(3,5), F(4,5)), (F(4,5), F(-3,5))]
def chord(x, y):
    return sum((a-b)**2 for a,b in zip(x,y))
cut = (1,0)
avg = tuple(sum(ab)/2 for ab in zip(*q))
double = sum(chord(x,y) for x,y in product(q, repeat=2))/4
single = sum(chord(x,cut) for x in q)/2
assert double == 2*single - 2*chord(avg,cut)
assert double > single
print('coincident rails', single, double)
