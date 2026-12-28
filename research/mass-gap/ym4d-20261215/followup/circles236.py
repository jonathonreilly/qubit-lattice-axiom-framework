"""Exact tests of TC236. The enumeration uses probabilities on complete circles."""
from fractions import Fraction as F
from itertools import product


def checks(pi, kernel, eigs, n):
    states = range(len(pi))
    def z(k):
        return sum(a**(2*k) for a in eigs)
    def h(k):
        return (z(k)**2 - z(2*k))/2
    def orient(x, y, b=n):
        straight = kernel(b,x[0],y[0])*kernel(b,x[1],y[1])
        crossed = kernel(b,x[0],y[1])*kernel(b,x[1],y[0])
        s = straight + crossed
        return straight, s, (straight-crossed)/s
    entries = [F(0)]*9
    for w in product(states, repeat=6):
        x,y,t = w[:2],w[2:4],w[4:]
        a,s,f = orient(x,y)
        b,u,g = orient(x,t)
        W = kernel(2,y[0],t[0])*kernel(2,y[1],t[1])
        for j in w:
            W *= pi[j]
        U,V = (f*f+g*g)/2, (f-g)**2/2
        assert 0 <= V <= 2*U <= 2
        entries = [p+W*q for p,q in zip(entries, (
            a*b,a*b*U,a*b*V,s*u*U,s*u*V,s*u*f*g,
            s*u*(1+f*g)*U,s*u*(1+f*g)*V,s*u))]
    raw,U,V,S,T,cross,C,D,total = entries
    assert raw == z(n+1)**2 and C == 4*U and D == 4*V
    assert cross == 4*h(n+1) and T == S-cross and C >= S/2
    assert T/S != V/U  # dropping the pairing factor
    norm, change, shifted = F(0),F(0),F(0)
    for w in product(states, repeat=4):
        x,y = w[:2],w[2:]
        _,s,f = orient(x,y)
        _,t,_ = orient(x,y,n+2)
        W = pi[x[0]]*pi[x[1]]*pi[y[0]]*pi[y[1]]
        norm += W*(f*s)**2
        change += W*(s-t)**2
        shifted += W*s*t*f**2
    assert norm == 4*h(n) and shifted == S
    assert change == 4*sum((x*y)**(2*n)*(1-(x*y)**2)**2
                            for i,x in enumerate(eigs) for y in eigs[i:])
    return V/U


def bit(p,n):
    pi = (1-p,p)
    a = F(1,4)
    def ker(t,x,y):
        return 1+(int(x==y)/pi[y]-1)*F(1,2)**t
    v = checks(pi,ker,(F(1),F(1,2)),n)
    r = F(1,2)**n
    R,j,k = r/(p*(1-p)),(1-r)**2,(1-a*r)**2
    assert v == (1-a)*(R*(1-r)*(1+a*r)+2*j*(1-a*r*r))/(a*R**2+(k+a*j)*R+2*j*k)
    return v


def ker3(t,x,y):
    f,g = (8,-1,-1),(0,1,-1)
    return 1+F(f[x]*f[y],8*2**t)+F(9*g[x]*g[y],8*3**t)


if __name__ == '__main__':
    checks((F(1,9),F(4,9),F(4,9)),ker3,(F(1),F(1,2),F(1,3)),4)
    p = F(1,2**100)
    assert bit(p,20) < F(1,10**20)
    assert abs(bit(p,180) - F(3,4)) < F(1,10**20)
    assert abs(bit(F(1,2),20) - F(3,4)) < F(1,1000)
    print("TC236: six-row identities, pairing factor, rare early failure and late recovery passed")
