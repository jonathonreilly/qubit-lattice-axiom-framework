"""Finite rational diagnostics only. No Wilson estimates."""
from fractions import Fraction as F
from itertools import permutations, combinations, product
from collections import Counter
from math import prod, comb, isqrt

def verify_returns():
    # A positive Markov Gram kernel with constant and one orthogonal component.
    pi = [F(1,20), F(1,20), F(9,10)]
    w = [F(2), F(3), F(-5,18)]
    assert sum(pi)==1 and sum(p*v for p,v in zip(pi,w))==0
    pair = [[a*b*(1+x*y) for b,y in zip(pi,w)] for a,x in zip(pi,w)]
    assert min(map(min,pair))>0 and list(map(sum,pair))==pi
    ratio = F(1)
    for block in [[0,1],[2]]:
        prob = sum(pi[i] for i in block)
        both = sum(pair[i][j] for i in block for j in block)
        for i in block:
            p = pi[i]/prob
            q = sum(pair[i][j] for j in block)/both
            raw = (pair[i][i]/pi[i]**2)/(both/prob**2)
            adjusted = (pair[i][i]/both/q**2)*(q/p)**2
            assert raw==adjusted
            ratio *= raw**int(20*pi[i])
            # conditional Jensen second moment domination by the return
            assert sum((pair[i][j]/pi[i])**2/pi[j] for j in range(3))<=pair[i][i]/pi[i]**2
    assert ratio==F(800,841)<1
    print("exp(20 times signed return increment)",ratio)
def verify_seams():
    # Entropies as products, exp(N * H), so equality is rational.
    def exp_entropy(cols):
        hist=Counter(tuple(x[i] for i in cols) for x in rows)
        r=F(1)
        for a in hist.values():
            r*=F(len(rows),a)**a
        return r
    def exp_info(a,b,c=''):
        return exp_entropy(a+c)*exp_entropy(b+c)/exp_entropy(c)/exp_entropy(a+b+c)
    for kind in range(3):
        rows=[]
        for a,b,e in product(range(2),repeat=3):
            v=[(a,b,b,a),(a,b,e,e),(a,b,a^b,b^e)][kind]
            rows.extend([dict(zip("abcd",v))]*(1+kind*a+kind*e*b))
        lhs=exp_info("ab","cd")/exp_info("a","c")/exp_info("b","d")
        tc=exp_info("ac","bd")/exp_info("a","b")/exp_info("c","d")
        cond=exp_info("a","d","c")*exp_info("b","c","a")*exp_info("b","d","ac")/exp_info("b","d")
        assert lhs==tc==cond
        if kind==0:
            assert lhs==4**len(rows)
    print("signed entropy identity and both expansions agree on 3 laws")
def verify_incidence():
    E = (1,2,3)
    # Direct enumeration in increasing order, compared with independent contraction.
    masks = Counter(frozenset(p[:2]) for p in permutations(E))
    rhs = Counter({frozenset(g):len(list(permutations(g))) for g in combinations(E,2)})
    assert masks==rhs and sum(masks.values())==6
    print("bubble subtrees per edge pair",sorted(masks.values()))
    # In a four-edge cycle missing a face the pinned row is a forest.
    # Count masks for which any one of two disjoint cycles survives.
    dist = Counter(sum(all(bits[k:k+4]) for k in [0,4]) for bits in product((0,1), repeat=8))
    assert [dist[t] for t in range(3)]==[225,30,1]
    print("two disjoint squares, masks by number intact",sorted(dist.items()))
def verify_pin_change():
    # Enumerate the circle and reconstruct each observation via two bridges.
    states = range(2)
    K = ((3, 1), (1, 2))
    rings = {(x,a,y,b): K[x][a]*K[a][y]*K[y][b]*K[b][x]
             for x,a,y,b in product(states,repeat=4)}
    z = sum(rings.values())
    prob = {h:F(w,z) for h,w in rings.items()}
    def channel(x,i,v):
        # Probabilities over counting measure. Density range [1/2,3/2] for uniform base.
        return F(1,2)+(2*v-1)*(2*x-1)*F(i+1,12)
    slots = (0,1,2)
    p = F(1,3)
    def weight(s,k):
        return p**s*(1-p)**(k-s)
    integrated = F(0)
    total = Counter()
    for size in range(4):
        for S in combinations(slots,size):
            total[S] -= weight(size,3)
            for e in set(slots)-set(S):
                # Integral of theta^size (1-theta)^(2-size)
                coeff = sum(comb(2-size,i)*(-1)**i*p**(size+i+1)/(size+i+1)
                            for i in range(3-size))
                total[tuple(sorted((*S,e)))] += coeff
                total[S] -= coeff
                for u in product(states,repeat=size):
                    obs = [prod(channel(x,i,v) for i,v in zip(S,u)) for x in states]
                    m = sum(mass*obs[x] for (x,a,y,b),mass in prob.items())
                    d = sum(mass*obs[x]*obs[y] for (x,a,y,b),mass in prob.items())
                    assert d>=m*m
                    paired = {(x,a,y,b): mass*obs[x]*obs[y]/d
                              for (x,a,y,b),mass in prob.items()}
                    joint = {}
                    single = F(0)
                    for a,b in product(states,repeat=2):
                        z0 = sum(K[a][x]*K[x][b] for x in states)
                        z1 = sum(K[a][x]*K[x][b]*obs[x] for x in states)
                        joint[a,b] = z1*z1/(z*d)
                        assert joint[a,b]==sum(paired[x,a,y,b] for x,y in product(states,repeat=2))
                        single += F(z0,z)*z1
                    assert single==m
                    assert sum(joint.values())==1
                    for v in states:
                        f = [2*channel(x,e,v) for x in states]
                        q = sum(mass*f[x] for (x,a,y,b),mass in paired.items())
                        Q = sum(mass*f[x]*f[y] for (x,a,y,b),mass in paired.items())
                        means = {}
                        for a,b in joint:
                            w = [obs[x]*K[a][x]*K[x][b] for x in states]
                            means[a,b] = sum(w[x]*f[x] for x in states)/sum(w)
                        assert Q-q*q==sum(joint[h]*(means[h]-q)**2 for h in joint)
                        integrated += coeff*m*(Q-q*q)/2
    assert total[()]==-1 and all(t==0 for s,t in total.items() if s)
    assert integrated>0
    print("paired pin bridge variance and integrated mask coefficients agree for 3 slots")

def verify_square():
    # Noncommuting Q8, encoded by signed integers 1,i,j,k. Only the 2-D character is used.
    group = (1,-1,2,-2,3,-3,4,-4)
    table = ((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    def mul(x,y):
        return (1 if x*y>0 else -1)*table[abs(x)-1][abs(y)-1]
    def inv(x):
        return x if abs(x)==1 else -x
    def chi(x):
        return 2*x if abs(x)==1 else 0
    def density_times_two(v,x):
        return 2+chi(mul(v,inv(x)))//2
    # Three identity links and a variable fourth. Gauge and average all four vertices.
    first = (2,3,-4)
    hol = mul(mul(*first[:2]),first[2])
    trees = Counter()
    for g in product(group,repeat=4):
        trees[g[0],g[3]] += prod(density_times_two(first[i],mul(g[i],inv(g[i+1]))) for i in range(3))
    f = {}
    for U,v in product(group,repeat=2):
        raw = sum(mass*density_times_two(v,mul(mul(g3,U),inv(g0))) for (g0,g3),mass in trees.items())
        f[U,v] = F(raw,8**4*2**4)
        assert f[U,v]==1+F(1,8)**4*chi(U)*chi(mul(hol,v))
    # Joint holonomies are equal with probability 1/3, otherwise independent and uniform.
    def cov(values):
        return (sum(x*x for x in values)/8-(sum(values)/8)**2)/3
    B = sum(cov([f[U,v] for U in group]) for v in group)/8
    assert B==F(1,8)**8*cov([F(chi(U)) for U in group])
    print("quaternion group square convolution on 64 pairs, variance", B)

def verify_thermal_ceiling():
    # The normalized half-transfer R has positive determinant and HS norm 1.
    # Bound the square roots by rational intervals, before introducing logarithms.
    R = ((F(5,7),F(2,7)),(F(2,7),F(4,7)))
    assert R[0][0]*R[1][1]>R[0][1]**2
    pairs = tuple(product(range(2),repeat=2))
    assert sum(R[x][y]**2 for x,y in pairs)==1
    def bounds(a):
        scale = 10**18
        n = isqrt((a.numerator*scale**2)//a.denominator)
        return F(n,scale),F(n+1,scale)
    def chan(i,x,u):
        return F(1,2)+(2*x-1)*(2*u-1)*F(i+1,12)
    for k in range(3):
        jlo = jhi = blo = bhi = nextlo = nexthi = 0
        for u in product(range(2),repeat=k):
            weights = [prod(chan(i,x,v) for i,v in enumerate(u)) for x in range(2)]
            joint = {(x,y):R[x][y]**2*weights[x]*weights[y] for x,y in pairs}
            d = sum(joint.values())
            lo,hi = bounds(d)
            jlo += lo
            jhi += hi
            B = 0
            for v in range(2):
                aug = sum(joint[x,y]*chan(k,x,v)*chan(k,y,v) for x,y in pairs)
                a,b = bounds(aug)
                nextlo += a
                nexthi += b
                q = sum(joint[x,y]*chan(k,x,v) for x,y in pairs)/d
                B += 2*(aug/d-q*q)
            assert B>0
            blo += lo*B
            bhi += hi*B
        assert jlo>=1 and nexthi<R[0][0]+R[1][1]
        assert nextlo-jhi>bhi/3 and nexthi-jlo<blo  # C=3/2, c=1/2
    print("positive length increments and half-transfer ceiling, 3 strict steps by rational enclosure")

if __name__=="__main__":
    verify_returns()
    verify_seams()
    verify_incidence()
    verify_pin_change()
    verify_square()
    verify_thermal_ceiling()
