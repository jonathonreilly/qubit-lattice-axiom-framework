"""Finite controls for RB268. No Wilson sampling or estimate of its exponent."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sympy as s


def strides():
    # Check flat coverage in four dimensions, including reflected indexing.
    for d,m in [(2,2),(2,4),(4,2)]:
        pairs = product(product(range(m),repeat=4),product(range(d),repeat=4))
        pts = {tuple(d*a+b for a,b in zip(i,j)) for i,j in pairs}
        assert pts == set(product(range(d*m),repeat=4))
        assert {tuple(d*m-1-a for a in x[::-1]) for x in pts} == pts
        wrong = {a+b for a in range(m) for b in range(d)}
        assert len(wrong)<d*m
    for d in (4,8,16):
        for t in [F(1,2**k) for k in range(0,60,3)]:
            b,delta=F(1),F(1,5)
            for i in range(16):
                assert b <= max(F(1,2**i),d**i*t/delta)
                b=max(b/2,d**(i+1)*t/delta)


def tensor():
    # A diagonal map preserves constants. Projection of the total energy
    # band is a subprojection of the product of the individual bands.
    energies = (0,0,1,2,3)
    singular = (F(1),F(1,12),F(1,5),F(1,10),F(1))
    for n in range(1,7):
        vals=[[],[],[]]
        for idx in product(range(5),repeat=n):
            if sum(energies[i] for i in idx)>2:
                continue
            assert all(energies[i]<=2 for i in idx)
            deg=sum(i!=0 for i in idx)
            vals[min(deg,2)].append(prod(singular[i] for i in idx))
        assert max(vals[0])==1 and max(vals[1])==F(1,5)
        if n>=2:
            assert max(vals[2])==F(1,25)
            assert F(1,5)*n != max(vals[1])
    # Fourth moment and common sign negative control.
    for n in range(2,9):
        weights=list(range(1,n+1))
        a=sum(x*x for x in weights)
        b=sum(x**4 for x in weights)
        f=sum(sum(x*y for x,y in zip(z,weights))**4
              for z in product([-1,1],repeat=n))
        assert F(f,2**n)==3*a*a-2*b
        assert sum(weights)**4>3*a*a-2*b


def tails():
    eta=s.symbols('eta', positive=True)
    th=eta/(1+eta)
    q=2/(1-th)
    assert s.simplify((q/2-1)/q-th/2)==0
    assert s.simplify(s.Rational(1,4)-(1-q/4)/q-th/2)==0
    assert s.simplify(s.Rational(1,4)-1/(2*q)-th/4)==0
    t,T=s.symbols('t T',positive=True)
    for power in [2,4]:
        f=(1+t)**(-power)
        assert s.limit(f.subs(t,t+T)/f,t,s.oo)==1
        assert s.limit(f.subs(t,2*t)/f,t,s.oo)==F(1,2**power)
    assert s.limit(t**2/(1+t)**4,t,s.oo)==0


if __name__=='__main__':
    strides()
    tensor()
    tails()
    print('RB268 stride, product, tail balance and late returns passed')
