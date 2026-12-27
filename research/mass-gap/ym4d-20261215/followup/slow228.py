"""Outward integer arithmetic for the two Wilson tilt cap inequalities."""
from math import isqrt
Q=10**8
def up(x,y):return -(-x//y)
def rt(x):return isqrt(max(0,x))+1
def bounds():
    # v=h/100.  z in [.7,1] rounded up by 1/Z.  Absolute derivative <=14.
    Z=20000
    for h in (25,30,35,38,40,43,46,50,55,60,65):
        b=max(8*h*z*z*(Z*Z-z*z)-400*(Z-z)*Z**3 for z in range(7*Z//10,Z+1))
        yield 9*h*Q//800, up(9*Q*(b+1400*Z**3),200*Z**4)
slopes=list(bounds())
def cells(n):
    assert Q%n==0
    for k in range(-n,n):
        x=k*Q//n;y=x+Q//n
        low=x+isqrt(24*Q*Q+x*x)
        L=y+rt(24*Q*Q+y*y)
        m=min(low*x,L*x)
        M=max(low*y,L*y)
        K=0
        for a,B in slopes:
            A=a+Q//4
            N=rt(A*A+up(L*L,16)-A*m//(2*Q))
            K=max(K,6*Q-L+a*(5*Q*Q-M)//(Q*Q)-B+5*Q//4-N)
        yield (x,y,L,K,rt(Q*Q-min(x*x,y*y)))
def check(n,price,power):
    grid=list(cells(n))
    for x,y,L,K,h in grid:
        for u,v,T,J,l in grid:
            a=max(-Q,Q-(price*Q+power*J)//L)
            b=max(-Q,Q-(price*Q+power*K)//T)
            if a+b<=0:continue
            d=min(x*u,x*v,y*u,y*v)-h*l
            if d<a*b and (a*b-d)**2>(Q*Q-a*a)*(Q*Q-b*b):
                return x,u,a,b,d,K,J
    return None
if __name__=='__main__':
    assert check(250,260*Q//100,99*Q//100) is None
    print("Every pair of 500 intervals passes at 2.60 and 0.99.")
    # Antipodes with lengths 6 and 4, opposite five final staples.
    # With the reduced weight K in the text one end has K=0.
    # The code uses max(0, tangent bounds).  Evaluate the opposite bound
    # as 2 + 9a - B + 5/4 - (a + 1/4 + 1) = 2 + 8a - B.
    kp=max(0,max(2*Q+8*a-B for a,B in slopes))
    assert 3*(8*Q-220*Q//100) > 2*(220*Q//100+99*kp//100+1)
    print("Antipodes preclude 2.20 with the same reduced charge.")
