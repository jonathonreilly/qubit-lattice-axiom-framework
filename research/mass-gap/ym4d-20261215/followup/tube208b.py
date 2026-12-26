"""Exact finite diagnostics for TB208b. No simulation or trajectory data."""
from fractions import Fraction as Q
from itertools import product
from math import prod

SIGNS = (-1,1)


def cycle(odds):
    """Positive ratio of equal/unequal *paired* masses on the cycle."""
    j = len(odds)//2
    tanhs = [(z-1)/(z+1) for z in odds]
    p, q = prod(tanhs[:j]), prod(tanhs[j:])
    theta = (p+q)/(1+p*q)
    z = c = Q(0)
    pair = {(s,t): Q(0) for s,t in product(SIGNS,repeat=2)}
    for s in product(SIGNS,repeat=2*j):
        w = prod(u if x==y else Q(1) for u,x,y in zip(odds,s,s[1:]+s[:1]))
        z += w
        c += w*s[0]*s[j]
        pair[s[0],s[j]] += w
    assert c==z*theta and abs(theta)<=abs(p)+abs(q)
    for (s,t),w in pair.items():
        assert w/z==(1+s*t*theta)/4
    # A lost closing arc or absolute sign gives the wrong answer.
    assert theta!=p and theta!=abs(p)+abs(q)
    F,H={1:Q(5),-1:Q(-2)},{1:Q(3),-1:Q(1,9)}
    second = sum(w*F[s]**2*H[-t]**2 for (s,t),w in pair.items())/z
    assert (1-abs(theta))*((F[1]-F[-1])*(H[1]-H[-1]))**2 <= 16*second
    return theta


def compare_products(theta):
    z = list(product(SIGNS,repeat=len(theta)))
    plus = [prod((1+s*u)/2 for s,u in zip(k,theta)) for k in z]
    minus = [prod((1-s*u)/2 for s,u in zip(k,theta)) for k in z]
    assert sum(plus)==sum(minus)==1
    discr = sum((a-b)**2/(2*(a+b)) for a,b in zip(plus,minus))
    chi = sum((a-b)**2/b for a,b in zip(plus,minus))
    costs = [4*t*t/(1-t*t) for t in theta]
    assert discr<=2*sum(t*t for t in theta)
    assert chi==prod(1+d for d in costs)-1
    assert chi>sum(costs) # dropping simultaneous changes is unsafe


def projected_posterior():
    # Two central spins in a common field, one exterior sign.
    # Integrate one interior spin to keep the actual masses unnormalized.
    A=list(product(SIGNS,repeat=2))
    visits={(a,h):prod((Q(2) if u==1 else Q(3))*
                        sum((Q(3) if u==v else Q(1))*
                            (Q(5) if v==h else Q(2)) for v in SIGNS)
                        for u in a) for a in A for h in SIGNS}
    norm=sum(visits.values())
    p={key:v/norm for key,v in visits.items()}
    ap={a:sum(p[a,h] for h in SIGNS) for a in A}
    hp={h:sum(p[a,h] for a in A) for h in SIGNS}
    exact=sum((v-ap[a]*hp[h])**2/(ap[a]*hp[h]) for (a,h),v in p.items())
    # A paired swap for an endpoint manifests a product of local odds.
    cost=Q(0)
    kernel=lambda u,h:sum((Q(3) if u==v else Q(1))*
                          (Q(5) if v==h else Q(2)) for v in SIGNS)
    for (a,h),v in p.items():
        for (b,j),w in p.items():
            odds=[kernel(x,h)*kernel(y,j)/(kernel(x,j)*kernel(y,h))
                  for x,y in zip(a,b)]
            ts=[(q-1)/(q+1) for q in odds]
            cost+=v*w*(prod(1+4*t*t/(1-t*t) for t in ts)-1)
    assert 0<exact<=cost


def adverse_controls():
    # A fixed rare wall can carry the whole normalized global overlap.
    eps=Q(1,137)
    data=[(w,s,t,(eps if w else 1-eps)*Q(1,4)*(1+(s*t if w else 0)))
          for w,s,t in product((0,1),SIGNS,SIGNS)]
    coeff=sum(p*w for w,s,t,p in data)
    global_corr=sum(p*w*s*t/eps for w,s,t,p in data)
    assert coeff==eps and global_corr==1
    # A fair static sign is known at the wall.
    assert sum(Q(s*s,2) for s in SIGNS)==1
    conditional = sum(Q((s-s)**2,2) for s in SIGNS)
    assert conditional==0


if __name__=='__main__':
    theta=[cycle([Q(3),Q(1,5)]),
           cycle([Q(5,3),Q(7),Q(1,4),Q(9,2)]),
           cycle([Q(4),Q(3),Q(1,2),Q(6),Q(2),Q(8)])]
    compare_products(theta)
    projected_posterior()
    adverse_controls()
    print('TB208b signed cycles, joint chi-square, mixed posterior and rare walls passed')
