"""Exact finite checks for BR308. Power controls are algebraic."""
from fractions import Fraction as F

def counts():
    for D in (3, 11):
        for K in (8*D, 10*D+2):
            n=K//(2*D)
            for m in (2,7):
                for k in (1,3,16):
                    s=64*m*K*k
                    assert F(s**3,(n*k)**3)==F(64*K,n)**3*m**3
                    assert F(s**3,(n*k)**3)>F(64*K,n)**3*m**2

def temperatures():
    # Replace exp(-g T) by 2**(-T) on integral physical delays.
    for T in (4,12,48):
        massive=F(1,2**T)
        massless=F(1,(1+T)**3)
        for m in (2,32,512):
            density=massive+massless/m
            assert density>=massive
            assert m*(density-massive)==massless
            if T==48:
                assert density>massive*1000
    for q in (F(1,5),F(4,5)):
        # One excitation, period weight q.
        ratio=(1+q)**2/(1+q*q)
        assert 1+q<ratio<(1+q)**2
        assert (1+q)**2/(1+q)**2<1+q

if __name__=='__main__':
    counts()
    temperatures()
    print('BR308 finite controls passed')
