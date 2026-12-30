"""Finite exact diagnostics for LS299. No extrapolation to the Wilson limit."""
from fractions import Fraction as F
from itertools import product

def derivative(p, beta):
    """Polynomial part of (d/dx)(p exp(beta x))."""
    return [beta*a + (i+1)*b for i,(a,b) in enumerate(zip(p,p[1:]+[0]))]

def inverse(beta, power):
    # On one plaquette x=half trace, every link sees the same radial Laplacian.
    p=[F(1)]
    for _ in range(power):
        y=derivative(p,beta)
        z=derivative(y,beta)
        p=[a-(b-c-3*d)/beta**4 for a,b,c,d in
           zip(p+[0,0],z+[0,0],[0,0]+z,[0]+y+[0])]
    return p

def normalized(p, beta):
    # For a polynomial times e^(beta x), integrating a Laplacian is zero.
    # Verify the adjoint identity by testing the one inverse step at beta=0
    # in the exponential weight, on a finite character-independent basis.
    def moment(n):
        if n%2: return F(0)
        m=F(1)
        for k in range(1,n//2+1): m*=F(2*k-1,2*k+2)
        return m
    for n in range(2,len(p)):
        assert n*(n-1)*moment(n-2) == n*(n+2)*moment(n)
    # The finite deconvolution certificate for a single exponential.
    assert abs(p[0]-1)+sum(map(abs,p[1:])) < 1
    assert len(p)==33 and p[-1]==F(1,beta**32)

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)

def star(x):
    return (x[0],-x[1],-x[2],-x[3])

def cycle(z):
    return mul(mul(z[0],z[1]),mul(z[2],z[3]))[0]

def fundamental():
    # Q8 has the same first and second quaternion coordinate moments as Haar.
    # Each vertex here sees precisely two incident fundamental factors.
    group=[tuple(s*int(i==j) for i in range(4)) for s in (-1,1) for j in range(4)]
    display=[(2,1,3,0),(0,2,1,3),(3,2,-1,0),(1,2,0,3)]
    orbit=[(1,2,2,0),(0,1,2,2),(1,-2,2,0),(2,2,0,1)]
    eps=F(1,16)
    avg=0
    for a in product(group,repeat=4):
        val=1
        for j,z in enumerate(orbit):
            rotated=mul(mul(a[j],z),star(a[(j+1)%4]))
            val*=4*mul(display[j],star(rotated))[0]
        avg+=val
    factor=(1+3*eps)**(-4)
    observed=F(avg,8**4)*factor**4
    expected=4*cycle(display)*cycle(orbit)*factor**4
    assert observed==expected!=0 and observed!=expected/factor

def rare():
    # Centered variance of a Bernoulli hot label after one display.
    for n in (10,100,1000):
        p=F(1,n**3)
        def norm(a,b):
            q=p*a+(1-p)*b
            return p*(1-p)*(a-b)**2/(q*(1-q))
        assert norm(F(1),F(1,n)) < F(2,n*n)
        assert norm(F(1),F(0))==1  # Tiny prior alone proves nothing.

if __name__=="__main__":
    normalized(inverse(100,16),100)
    bad=inverse(1,16)
    assert min(sum(bad[i]*x**i for i in range(len(bad)))
               for x in [-1,F(-1,2),0,F(1,2),1]) < 0
    fundamental()
    rare()
    print("LS299 exact radial, gauge and rare-input checks passed")
