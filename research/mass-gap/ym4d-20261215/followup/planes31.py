"""Small deterministic tests of CP31. No data from simulations or network."""
from math import exp, tanh, factorial, sqrt, log
from itertools import combinations, product
from fractions import Fraction as F


def cyclic(rate, extent, k):
    return (exp(-k*rate)+exp(-(extent-k)*rate))/(1+exp(-rate*extent))


def check_plane(N, fast_axes, stride=8):
    n = N*stride
    slow_axes = 3-fast_axes
    fast = [cyclic(1,N,i) for i in range(N)]
    slow = [cyclic(stride/n**2,N,i) for i in range(N)]
    assert abs(sum((-1)**i*p for i,p in enumerate(fast))-tanh(N/2)*tanh(.5))<1e-10
    def response(t):
        alpha = exp(-2*(t+1)/n**2)
        ret = 0.
        for k in range(1,31,2):
            f = sum((-1)**i*x**k for i,x in enumerate(fast))
            s = sum(x**k for x in slow)/N
            ret += alpha**k*f**fast_axes*s**slow_axes/factorial(k)
        return exp(-1)*ret
    limit = exp(-1)*sum(tanh(k/2)**fast_axes/factorial(k) for k in range(1,31,2))
    assert 0 < response(n) < response(0)
    if N==512:
        assert abs(response(n)/limit-1)<.002
    return response(n)/response(0)


for f in range(3):
    vals=[check_plane(N,f) for N in [8,32,128,512]]
    assert vals==sorted(vals)
    print("fast axes",f,"survival",*[round(v,5) for v in vals])

# Discrete random single-edge swap steps, checking the exact tagged
# domination and magnetization on a small cube, independently of refresh.
sites=list(product(range(2),repeat=3))
edges=[(i,j) for i,j in combinations(range(8),2)
       if sum(x!=y for x,y in zip(sites[i],sites[j]))==1]
assert len(edges)==12
for k in (1,2,3,4):
    init=frozenset(range(k))
    counts={(init,0):1}
    for step in range(1,7):
        new={}
        for (A,tag),mult in counts.items():
            for u,v in edges:
                tr={u:v,v:u}
                key=frozenset(tr.get(x,x) for x in A),tr.get(tag,tag)
                new[key]=new.get(key,0)+mult
        counts=new
        ret=sum(c for (A,_),c in counts.items() if A==init)
        tag=sum(c for (_,j),c in counts.items() if j in init)
        assert ret<=tag and all(j in A and len(A)==k for A,j in counts)
        assert sum(counts.values())==12**step
        if k==1:
            assert ret==tag
for u,v in edges:
    for x in product((-1,1),repeat=8):
        y=list(x)
        y[u],y[v]=y[v],y[u]
        assert sum(x)==sum(y)
print("24 tagged bounds, 3072 exact conservation checks")
for s in [4,16,1024,65536]:
    j=round(log(2*s)**2)
    a,b=F(1,s),F(s-1,s)
    # Diagonal of G^(2j) for the full-rank equicorrelation control.
    diag=a**(2*j)+(b**(2*j)-a**(2*j))/s
    assert b**(2*j)/s<=diag<=b**(2*j)
print("4 high-power price radius checks")
