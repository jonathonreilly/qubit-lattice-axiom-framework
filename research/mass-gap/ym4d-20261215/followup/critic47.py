"""CR47. Exact finite controls, Python standard library. No Wilson data."""
from fractions import Fraction as Q
from itertools import product


def avg(p, g):
    return sum(v*g(x) for x, v in p.items())


def draw2(p, g):
    return avg(p, lambda x: avg(p, lambda y: g(x, y)))


def bit_pair(p, a, b):
    states = tuple(product(range(2), repeat=2))
    pi = {x: (p if x[0] else 1-p)/2 for x in states}
    k = {x: {y: (1+a*(x[0]-p)*(y[0]-p)/(p*(1-p))) *
             (1+b*(-1)**(x[1]+y[1])) for y in pi} for x in pi}
    assert all(avg(pi, r.get) == 1 and min(r.values()) > 0 for r in k.values())
    return pi, k


def gram(pi, k):
    return {(x,y): avg(pi,lambda z:k[x][z]*k[y][z]) for x,y in product(k, repeat=2)}


def row(pi, k, x):
    w = {z:pi[z]*k[x][z]**2 for z in pi}
    return {z: v/sum(w.values()) for z,v in w.items()}


def bounded_swap(pi, k, x, y):
    def term(a, b):
        u, v = k[x][a]*k[y][b], k[y][a]*k[x][b]
        return 2*u*v/(u*u+v*v)
    wx, wy = row(pi,k,x), row(pi,k,y)
    return avg(wx,lambda a:avg(wy,lambda b:term(a,b)))


def prefix():
    p,a,b = Q(1,7), Q(3,4), Q(2,5)
    pi,k = bit_pair(p,a,b)
    K = gram(pi,k)
    H = avg(pi,lambda x: K[x,x])
    assert H == (1+a*a)*(1+b*b)
    nu = {x: pi[x]*K[x,x]/H for x in pi}
    assert sum(nu.values()) == 1 and nu != pi
    def pairs(x,y):
        v = bounded_swap(pi,k,x,y)
        assert v == K[x,y]**2/(K[x,x]*K[y,y])
        return v
    def prefix_cost(i,law):
        value = 0
        for prefix in {x[:i] for x in law}:
            mass = sum(q for x,q in law.items() if x[:i] == prefix)
            posterior = {x:q/mass for x,q in law.items() if x[:i] == prefix}
            value += mass*draw2(posterior,pairs)
        return value
    ps = [prefix_cost(i,nu) for i in range(3)]
    assert ps[0] == (1+a**4)*(1+b**4)/H**2
    assert ps[0] < ps[1] < ps[2] == 1
    assert avg(nu,lambda x:pairs(x,x)) == 1
    assert prefix_cost(0,pi) != ps[0]
    print('prefix p[0:3]',*ps,'wrong stationary start',prefix_cost(0,pi))
    # Keep a record that can be reached through two different endpoint states.
    mu = {i:sum(v for z,v in pi.items() if sum(z)==i) for i in range(3)}
    r = {i:{z:avg(pi,lambda x:k[x][z]*(sum(x)==i))/mu[i] for z in pi}
         for i in mu}
    D = gram(pi,r)
    assert avg(mu,lambda x:D[x,x]) < H
    # Conditioning a pre-squared row and squaring a conditional mean differ.
    assert any(row(pi,r,1)[z] != avg(nu,lambda x:row(pi,k,x)[z]*(sum(x)==1))
               /avg(nu,lambda x:sum(x)==1) for z in pi)
    errors = []
    def connected(x,y):
        wx,wy = row(pi,r,x),row(pi,r,y)
        cross = unbalanced = 0
        for u,v,w in product(pi, repeat=3):
            P = wx[u]*wy[v]*pi[w]
            T = wy[u]*pi[v]*wx[w]
            ratio = (r[y][u]*r[x][w])/(r[x][u]*r[y][v])
            assert ratio*ratio*P == T
            cross += (P+T)*ratio/(1+ratio*ratio)
            unbalanced += 2*P*ratio/(1+ratio*ratio)
        errors.append(abs(cross-unbalanced))
        assert cross == D[x,y]/(D[x,x]*D[y,y])
        val = bounded_swap(pi,r,x,y)-2*cross+1/(D[x,x]*D[y,y])
        assert val == (D[x,y]-1)**2/(D[x,x]*D[y,y])
        return val
    C = draw2(mu,connected)
    rho = max(draw2(mu,lambda x,y:f[x]*f[y]*(D[x,y]-1))
              for f in product((-1,1),repeat=len(mu)))
    assert 8*C <= Q(333,106)*rho and rho*rho <= H*H*C
    assert max(errors) > 0
    print('unmixed cycle bias detected', max(errors)>0)
    print('pooled C rho (exact fractions)',C,rho)
    keep = {x:q for x,q in pi.items() if x[0] == 0}
    p2 = draw2(keep,lambda x,y:K[x,y]**2)
    KG2 = {(x,y):avg(keep,lambda z:K[x,z]*K[z,y]) for x,y in product(keep,repeat=2)}
    p4 = draw2(keep,lambda x,y:KG2[x,y]**2)
    assert p2 == (1-p*(1-a*a))**2*(1+b**4)
    assert p4/p2**2 == (1+b**8)/(1+b**4)**2
    print('kept mass and purity',sum(keep.values()),p4/p2**2)


def waits():
    for N in (5,10,20):
        L = 2**N
        p,r,s = Q(1,L),1-Q(1,L**4),Q(1,2)
        def norm2(w):
            return (p*(1-p)*r**(2*w)+s**(2*w))/4
        fixed,late = norm2(1)/norm2(0),norm2(N+1)/norm2(N)
        assert fixed < Q(1,3) and late > Q(9,10)
        print('L',L,'norm^2 ratios at 0 and log2(L)',f'{float(fixed):.8f}',f'{float(late):.8f}')
    # Thermal comparisons. Base-two time, gap log 2 and closing gap -log(1-1/L).
    for L in (16,64):
        T = 4*(L.bit_length()-1)
        fast = Q(1,2)**T
        slow = (1-Q(1,L))**T
        assert fast == Q(1,L**4)
        # Geometric upper by binomial domination and first-term lower.
        assert 1+L**3*fast <= (1+fast)**(L**3) <= 1/(1-L**3*fast)
        assert slow > Q(1,4)
        print('L',L,'gapped H upper',1/(1-L**3*fast),'soft H lower',1+L**3//4)


def rank_control():
    # Compress a flat channel with second eigenvalue 1/d on d^2 labels.
    for d in (8,64,512):
        M, r = d*d, Q(1,d)
        count = M-d
        top = r+(1-r)*Q(count,M)
        def tr(k):
            return top**k+(count-1)*r**k
        fixed, raised = tr(4)/tr(2)**2, tr(8)/tr(4)**2
        assert fixed < Q(1,3) and raised > Q(19,20)
        t = 1-Q(1,M)
        trace = (1+(M-1)*r)*(1+t)
        C = ((1+(M-1)*r*r)*(1+t*t)-1)/trace**2
        assert C < Q(1,M) and t > Q(9,10)
        print('labels',M,'p2 p4 C*labels',*(f'{float(v):.8f}' for v in (fixed,raised,C*M)))


if __name__ == '__main__':
    prefix()
    waits()
    rank_control()
