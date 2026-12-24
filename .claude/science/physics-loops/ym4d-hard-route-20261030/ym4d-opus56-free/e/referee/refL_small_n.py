# Referee L: does the sharper fold test (<= 0.064) also work for n < 12 ?  Same flow, same times a(b)=floor((8b+11)/14), 50 digits.
from decimal import Decimal as D, getcontext
getcontext().prec=50
def L(x): return (1+x).ln()
def f(r,x): return L(x)-L((r*x.ln()).exp())/r
def inv(r,v,lo,hi):
    for _ in range(150):
        m=(lo+hi)/2
        if f(r,m)<v: lo=m
        else: hi=m
    return hi
def a_of(b): return (8*b+11)//14
x0=D('0.0331'); assert f(D(2),x0)>D('0.032')
for n in range(3,14):
    b=2*n; a=a_of(b)
    if not (n<=a<b): print(n,'time a(b) not admissible'); continue
    x=((D(a)/n)*x0.ln()).exp(); mn=-x.ln()*b/a; ok=True
    while b<96:
        h=b+1
        for _ in range(3):
            v=D(h)/b*f(D(h)/a,x)
            if v>=f(D(b)/a,D(1)): ok=False; break
            x=inv(D(b)/a,v,x,D(1))
        if not ok: break
        a1=a_of(h); assert a<=a1<h
        x=((D(a1)/a)*x.ln()).exp(); a,b=a1,h; z=-x.ln()*b/a; mn=min(mn,z)
    print('n=%d: %s'%(n,'cap lost' if not ok else 'z at b=96: %.8f (need >= 6.815: %s), smallest z on the way %.6f, cap at (a,b)=(%d,96): %.4e'%(z,z>=D('6.815'),mn,a,x)))
