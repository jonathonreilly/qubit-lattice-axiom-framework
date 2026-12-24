"""Referee K.  Exact check (integers only) of a route for Proposition G.
Every inequality that is used is verified with Python integers; floats only propose candidates.
  side step at time a, side b -> h, cap Y/D -> X/D :
     choose V with (V/D)^a >= (X/D)^b and verify (1+Y/D)^h (1+V/D)^a <= (1+X/D)^b, 0<X<D.
     This is (G2):  b log(1+X)-a log(1+X^{b/a}) >= h log(1+y); it forces h log(1+y) < (b-a) log 2.
  time step a -> t: Y2 with (Y2/D)^a >= (X/D)^t.
  tail: X=2.1^3 y, verify 2.1(1-X/2-X^{b/a-1})>2 with V^a>=X^{b-a}.
  rate r: with a rational E>=e^r verify y_k E^{a_k} <= 1 at every stage and y_end 2.1^6 E^{a_end} <= 1."""
from fractions import Fraction as Fr
import math, sys
D=10**30

def exp_upper(r):
    """rational upper bound of e^r, 0<=r<1"""
    r=Fr(r); s=Fr(0); t=Fr(1)
    for k in range(1,25):
        s+=t; t=t*r/k
    s+=t*2      # remainder t(1+r/25+...)<=2t
    n=10**25
    return Fr(-((-s.numerator*n)//s.denominator),n)

def root_up(num, a):
    """least integer V with V^a >= num (integer), by Newton on ints"""
    if num==0: return 0
    x=1<<((num.bit_length()+a-1)//a+1)
    while True:
        y=((a-1)*x+num//x**(a-1))//a
        if y>=x: break
        x=y
    # x=floor(root)
    while x**a<num: x+=1
    return x

def power_up(X,p,a):
    """least integer V with (V/D)^a >= (X/D)^p, p>=a or any p>0"""
    # V^a >= X^p D^(a-p)
    if p>=a:
        num=X**p; den=D**(p-a)
        n=-((-num)//den)
    else:
        n=X**p*D**(a-p)
    return root_up(n,a)

def fval(X,a,b): return b*math.log1p(X)-a*math.log1p(X**(b/a))

def side(Y,a,b,h):
    y=Y/D; rhs=h*math.log1p(y)
    if rhs>=(b-a)*math.log(2): return None
    lo,hi=0.0,1.0
    for _ in range(200):
        m=(lo+hi)/2
        if fval(m,a,b)>rhs: hi=m
        else: lo=m
    for eps in (1e-13,1e-12,1e-11,1e-10,1e-9):
        X=int(hi*(1+eps)*D)+1
        if X>=D: return None
        V=power_up(X,b,a)
        assert V**a*D**(b-a)>=X**b
        if (D+Y)**h*(D+V)**a <= (D+X)**b*D**(h+a-b): return X
    return None

def run(name,route,y0,r,verbose=True):
    """route: list of (a,b)"""
    y0=Fr(y0); Y=-((-y0.numerator*D)//y0.denominator)
    a,b=route[0]; caps=[(a,b,Y)]
    ok=True
    for (t,h) in route[1:]:
        assert t>=a and h>=b and t<h
        X=Y
        if h>b:
            for i in range(3):
                X=side(X,a,b,h)
                if X is None: print(name,"FAILS at",(a,b),"->",(t,h),"side",i+1); return None
        Y=power_up(X,t,a) if t>a else X
        a,b=t,h; caps.append((a,b,Y))
    # tail
    y=Fr(Y,D); X=y*Fr(9261,1000)
    Xi=-((-X.numerator*D)//X.denominator)
    if Xi>=D: print(name,"tail: X>=1"); return None
    V=power_up(Xi,b-a,a)
    assert Fr(V,D)**a>=Fr(Xi,D)**(b-a)
    tail= Fr(21,10)*(1-Fr(Xi,2*D)-Fr(V,D))>2
    E=exp_upper(Fr(r))
    rate_ok=all(Fr(Y1,D)*E**a1<=1 for a1,b1,Y1 in caps)
    limit_ok=y*Fr(21,10)**6*E**a<=1
    # numerical rates
    rates=[(-math.log(Y1/D))/a1 for a1,b1,Y1 in caps]
    lim=(-math.log(Y/D)-6*math.log(2.1))/a
    if verbose:
        for (a1,b1,Y1),q in zip(caps,rates): print("   (%d,%d) cap %.4e  rate %.4f"%(a1,b1,Y1/D,q))
    print("%s start (%d,%d) y0=%s r=%s : tail condition %s ; y_k<=e^{-r a_k} at all stages %s ; limit %s ; least stage rate %.5f, limit rate %.5f"%(name,route[0][0],route[0][1],float(y0),r,tail,rate_ok,limit_ok,min(rates),lim))
    return caps,tail and rate_ok and limit_ok,min(min(rates),lim)

def parse(s): return [tuple(int(z) for z in p.split(',')) for p in s.split()]
if __name__=="__main__":
    mine=[("row1",'0.0081','0.177',"2,3 2,4 3,5 4,6 5,8 6,10 8,12 10,16 13,20 17,25 21,31 25,37 30,43 35,50 41,57 47,64 54,72 61,81 68,89 75,97 82,105 99,114"),
          ("row2",'0.0086','0.041',"2,3 2,4 3,5 4,6 5,8 6,10 8,13 11,17 14,22 18,28 23,36 29,45 36,56 45,68 56,83 68,100 82,118 97,137 113,157 130,178 159,200"),
          ("row3",'0.024','0.059',"1,2 2,3 2,4 3,5 4,6 5,8 6,10 8,13 10,16 13,20 17,26 21,33 27,41 34,51 42,62 51,75 61,88 72,102 84,117 97,133 111,149 125,166 139,183 169,200"),
          ("row4",'0.0275','0.044',"2,4 3,5 4,6 5,8 6,10 8,13 11,17 14,22 18,28 23,36 29,45 37,56 46,69 57,84 69,100 82,118 97,136 113,156 130,177 159,198"),
          ("row5",'0.092','0.073',"1,3 2,3 2,4 3,5 4,6 5,8 6,10 8,13 10,16 13,20 17,26 21,33 26,40 32,48 39,58 47,68 56,80 66,92 77,106 89,120 102,135 115,151 129,167 143,183 173,200"),
          ("row6",'0.165','0.063',"1,4 2,4 3,5 4,6 5,8 6,10 8,13 10,16 13,20 17,26 21,33 27,41 34,51 42,62 51,74 61,88 72,102 84,117 97,132 111,149 125,166 140,183 169,200")]
    allok=True
    for n,y,r,s in mine:
        out=run(n+" (my route)",parse(s),y,r,verbose=('-v' in sys.argv))
        allok=allok and out is not None and out[1]
    print("ALL SIX ROWS PROVED WITH MY ROUTES:",allok)
