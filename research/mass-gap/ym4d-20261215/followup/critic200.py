"""Finite entropy and pressure checks on a product of reversible spin rings.
Four independent spins at each lattice site, one chain in each direction.
These are algebraic controls, not data or a simulation of Yang--Mills.
"""
from itertools import product
from math import exp, fsum, log, prod

D, H, s = 8, 18, 34
T = ((5, 1), (1, 3))
powers = [((1, 0), (0, 1))]
for _ in range(s):
    powers.append(tuple(tuple(sum(a*b for a,b in zip(row,col))
                             for col in zip(*T)) for row in powers[-1]))

def trace(k):
    return powers[k][0][0] + powers[k][1][1]

def ring(k, indices):
    """Expose the chosen spins by summing all intervening paths."""
    cuts = list(indices) + [indices[0]+k]
    gaps = [b-a for a,b in zip(cuts,cuts[1:])]
    out = {}
    for x in product(range(2), repeat=len(indices)):
        out[x] = prod(powers[g][a][b] for g,a,b in
                      zip(gaps,x,x[1:]+x[:1])) / trace(k)
    assert abs(fsum(out.values())-1) < 1e-14
    return out

def pressure(*sizes):
    return fsum(log(trace(k))/k for k in sizes)

p = [pressure(H,*([D]*k+[s]*(3-k))) for k in range(4)]
V = H*s**3
R = V*(p[3]-p[0])
X = H*D**3*(p[3]-pressure(H,2*D,2*D,2*D))
assert 0 < X <= H*D**3*R/V <= 8*X
# Each doubling is half the collision entropy for its actual transverse set.
assert abs(X - H*D**2*(log(trace(D))-log(trace(2*D))/2)*3) < 2e-11
assert abs((log(2)+X-log(2)/8)-X-7*log(2)/8) < 1e-13
# Changing the arbitrary extensive action constant must cancel.
assert 8*(H*D**3) == H*(2*D)**3
assert 4*(H*D**3) != H*(2*D)**3

def KL(q,ref):
    return fsum(w*log(w/ref[x]) for x,w in q.items() if w)

def marginal(q,ids):
    ans = {}
    for x,w in q.items():
        z = tuple(x[i] for i in ids)
        ans[z] = ans.get(z,0)+w
    return ans

# Three disjoint observed pairs in the x, y, z directions and two singletons.
# On each cell read the spatial spin XOR its time spin. C reads the latter
# chain at a second time, at distance D, across the same temporal cut.
blocks = [(0,(0,4)), (1,(1,3)), (2,(6,7)), (0,(2,)), (1,(5,))]
time = ring(H,(0,D))
def block_law(axis,ids,k):
    size = len(ids)
    if k>axis:
        one = ring(D,(0,))
        spat = {x:prod(one[b,] for b in x) for x in product(range(2),repeat=size)}
    else:
        spat = ring(s,(0,2*D)[:size])
    return {(c,y): fsum(v*prod(time[a^b,d] for a,b,d in zip(x,y,c))
                          for x,v in spat.items())
            for c in product(range(2),repeat=size)
            for y in product(range(2),repeat=size)}

def build(k):
    bits = list(product(range(2),repeat=8))
    laws = [block_law(*arg,k) for arg in blocks]
    def pick(x,ii):
        return tuple(x[i] for i in ii)
    if k:
        reduced = [marginal(j,(1,)) for j in laws]
        return {y:prod(j[pick(y,ids),] for j,(_,ids) in zip(reduced,blocks))
                for y in bits}
    return {c+y:prod(j[pick(c,ids),pick(y,ids)] for j,(_,ids) in zip(laws,blocks))
            for c in bits for y in bits}

P = build(0)
assert abs(fsum(P.values())-1) < 1e-12
# A spatially nonuniform selection involving the pins and both grid halves.
Q = {x:w for x,w in P.items() if sum(x[:3]+x[9:14])%2 == x[15] and x[5]!=x[8]}
prob = fsum(Q.values())
Q = {x:w/prob for x,w in Q.items()}
h = KL(Q,P)
assert abs(h+log(prob)) < 1e-12
q = marginal(Q,range(8,16))
qs = [marginal(P,range(8,16))]+[build(k) for k in range(1,4)]
L, split = [], []
for k in range(4):
    width = 8 >> k
    total, loss = 0.,0.
    for start in range(0,8,width):
        ids = range(start,start+width)
        parent = marginal(q,ids)
        total += KL(parent,marginal(qs[k],ids))
        if k<3:
            half = width//2
            left = marginal(parent,range(half))
            right = marginal(parent,range(half,width))
            loss += KL(parent,{y:left[y[:half]]*right[y[half:]] for y in parent})
    L.append(total)
    if k:
        assert L[k] <= 2*L[k-1]+2*V*(p[k]-p[k-1])+1e-10
    if k<3:
        assert loss <= L[k]+R+1e-10
        split.append(loss)

joint = KL(q,qs[-1])
assert abs(joint-L[-1]-sum(split))<1e-11
qc = marginal(Q,range(8))
info = KL(Q,{x:qc[x[:8]]*q[x[8:]] for x in Q})
assert info+joint <= 16*h+21*R
# Conditional costs in the actual order, including the last prefix.
order = (4,7,0,5,3,6,1,2)
prefix = list(range(8))
chain = squares = 0.
for i in order:
    prior = marginal(Q,prefix)
    post = marginal(Q,prefix+[8+i])
    single = marginal(qs[-1],(i,))
    chain += KL(post,{a:prior[a[:-1]]*single[a[-1],] for a in post})
    squares += fsum(w*(2*(post.get(a+(1,),0)/w-single[1,]))**2 for a,w in prior.items())
    prefix.append(8+i)
assert squares <= 2*chain+1e-10 and abs(chain-info-joint)<1e-9
# Marginal comparisons alone miss the parity law and the hidden last sign.
U = {b:1/256 for b in product(range(2),repeat=8)}
even = {b:1/128 for b in U if sum(b)%2==0}
assert all(marginal(U,(j,))==marginal(even,(j,)) for j in range(8))
assert KL(even,U)>0.69 and marginal(even,range(7))==marginal(U,range(7))
# Nonidentical slab insertions. Test the exponential inequality directly.
for a,b in ((-2.,1.5),(1.,-2.25),(0.,0.)):
    joint0 = ring(s,(0,2*D))
    lhs = 2*log(fsum(w*exp((a*u+b*v)/2) for (u,v),w in joint0.items()))
    rhs = 2*(s/D*log(trace(D))-log(trace(s)))
    rhs += sum(log(fsum(w*exp(c*u) for (u,),w in ring(D,(0,)).items())) for c in (a,b))
    assert lhs <= rhs+1e-12
print("CR200 pressure, distinct insertions, selected entropy, ordered pins, parity and static controls passed")
