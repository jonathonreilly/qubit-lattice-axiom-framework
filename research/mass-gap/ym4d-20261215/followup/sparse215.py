"""SR215. Exact checks of geometry and a two-scale stationary comparison."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict
from math import prod

# Nonuniform spatial subdivisions. Group all private edges of each cell.
def geometry():
    grid = ((0,2,5), (0,2,5), (0,2,4), (0,2,4))
    dims = tuple(g[-1] for g in grid)
    def step(x,i):
        return tuple((a+(j==i))%dims[j] for j,a in enumerate(x))
    def site(x,i):
        if any(x[j] in grid[j] for j in range(4) if j!=i):
            return ('w', x, i)
        return ('c', tuple(max(v for v in grid[j] if v<=a) for j,a in enumerate(x)))
    near = defaultdict(set)
    for x in product(*map(range,dims)):
        for i,j in combinations(range(4),2):
            patch={site(x,i),site(x,j),site(step(x,j),i),site(step(x,i),j)}
            assert sum(v[0]=='c' for v in patch)<=1
            for u,v in combinations(patch,2):
                near[u].add(v)
                near[v].add(u)
                delta=abs(u[1][-1]-v[1][-1])
                assert min(delta,dims[-1]-delta)<=2
    assert max(len(near[u]) for u in near if u[0]=='w') <=18
    assert any(len(near[u])>18 for u in near if u[0]=='c')
    assert all(v[0]=='w' for u in near if u[0]=='c' for v in near[u])

signs=(-1,1)
eta=F(1,200)
# A visible independent sign with persistence r. The hidden chain has one
# private sign between consecutive wall signs. The bins retain only visible.
def step(u,v):
    return (1+eta*u*v)/2
weight={'wall':1,'private':2}
cost=2*eta/(1-eta)
alpha=4*cost
assert alpha < F(1,3)
assert 2*cost*weight['private'] <= alpha*weight['wall']
assert 2*cost*weight['wall'] <= alpha*weight['private']
for j in (1,2,3,4):
    hidden={(u,v):sum(prod(step(a,b) for a,b in zip((u,)+ys,ys+(v,)))
        for ys in product(signs,repeat=2*j-1)) for u,v in product(signs,repeat=2)}
    assert all(2*p == 1+(eta**(2*j))*u*v for (u,v),p in hidden.items())
    # Cross odds are unchanged by any positive one-sided endpoint weights.
    h={(u,v):p*(4+u)*(5-2*v) for (u,v),p in hidden.items()}
    odds=h[1,1]*h[-1,-1]/(h[1,-1]*h[-1,1])
    assert 1 < odds <= 1+alpha**j
    for r in (F(1,4), F(999999,1000000)):
        levels=(r**j, eta**(2*j), (r*eta**2)**j)
        # Pair of independent posterior endpoints on one visible path.
        shown=(r**j, F(0), F(0))
        for a,b in zip(levels,shown):
            assert abs(a-b) <= alpha**j*(1-a)/(1-alpha)
        assert 1+sum(x*x for x in levels) <= (1+alpha**j)**2*(1+sum(x*x for x in shown))
        if r>F(9,10):
            # Independent visible displays lose the slowly surviving state.
            assert r**j > alpha**j*(1-r**j)/(1-alpha)
        assert sum(4*p*p for p in hidden.values())==4*(1+eta**(4*j))
geometry()
print("SR215 weighted cells, pinned odds, posterior and false independence passed")
