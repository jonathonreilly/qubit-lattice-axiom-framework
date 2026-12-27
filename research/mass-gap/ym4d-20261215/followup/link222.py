"""Enumerate nonuniform circular Markov bridges and weak signs. Standard library."""
from math import sqrt, log, prod, fsum, exp
from itertools import product


def posterior(records, indices):
    result = {}
    for record, mass in records:
        key = tuple(record[i] for i in indices)
        result[key] = result.get(key,0.)+mass
    return result


def entropy(records, indices):
    return -fsum(p*log(p) for p in posterior(records,indices).values() if p)


def mi(records, a, b, c):
    return entropy(records,a+c)+entropy(records,b+c)-entropy(records,c)-entropy(records,a+b+c)


def bridge():
    w = [.13,.87]
    p = lambda t,x,y: (.62**t)*(x==y)+(1-.62**t)*w[y]
    N=10
    paths=[(x, prod(p(1,x[i-1],x[i]) for i in range(N))/(1+.62**N)) for x in product(range(2),repeat=N)]
    h = {t:fsum(q*log(p(t,x[0],x[t%N])) for x,q in paths) for t in range(1,N+1)}
    for v in range(1,N-1):
        d = h[v]-2*h[v+1]+h[v+2]
        assert abs(d-mi(paths,(1,),(v+1,),(0,(v+2)%N)))<2e-14 and d>=0
    for u in range(1,N-1):
        q1 = mi(paths,(1,), (1+u,), (0,))
        controls = posterior(paths,(0, 1+u))
        pair=posterior(paths,(0,1))
        pair0=posterior(paths,(0,))
        triple=posterior(paths,(0,1,1+u))
        j, max_log=0.,0.
        for x,y,z in product(range(2),repeat=3):
            f = triple[x,y,z]/controls[x,z]
            g = pair[x,y]/pair0[x,]
            j += .5*controls[x,z]*(sqrt(f)-sqrt(g))**2
            max_log=max(max_log, abs(log(f/g)))
        assert 2*j<=q1+1e-13 and q1<=2*(2+max_log)*j+1e-13
        for r in range(1,N-u):
            qr=mi(paths,(r,), (r+u,), (0,))
            assert abs(qr-(h[u]-h[r+u]+h[N]-h[N-r]))<2e-14
            assert qr<=r*q1+2e-14
    # Noise signs on disjoint increments of this same trajectory.
    m,b,alpha=3,2,.17
    law=[]
    for x,q in paths:
        f=[x[b*(k+1)]-x[b*(k+2)] for k in range(m)]
        for z in product((-1,1),repeat=m):
            law.append(((x[0],)+z,q*prod((1+alpha*y*v)/2 for y,v in zip(f,z))))
    dist=posterior(law, tuple(range(1,m+1)))
    cond=sum(log(2)-entropy(law,(0,i))+entropy(law,(0,)) for i in range(1,m+1))
    chi=log((2**m)*sum(x*x for x in dist.values()))
    assert cond <= mi(law,tuple(range(1,m+1)),(0,),()) + chi +1e-14
    p=2**(-30)
    # Rare, almost separated densities invalidate a uniform KL-to-J constant.
    a=[p,1-p]
    c=[1-p,p]
    div=sum(x*log(x/y) for x,y in zip(a,c))
    js=1-sum(sqrt(x*y) for x,y in zip(a,c))
    assert div/js>20
    print('Periodic bridge loss, ordered conditionals and signs passed. Large-ratio KL / J',div/js)


if __name__=='__main__':
    bridge()
