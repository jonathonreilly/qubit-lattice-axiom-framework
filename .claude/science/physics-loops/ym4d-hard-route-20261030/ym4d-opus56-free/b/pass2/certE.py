# Exact (rational) certificate for Theorem E.  k=L/t=3/2, transverse step c=2.
# Facts used: x-x^2/2 <= log(1+x) <= x (x>=0).  For s=r^2: h(s)=1.5log(1+s)-log(1+s^1.5) >= g(r)=1.5r^2-0.75r^4-r^3.
# h is increasing on [0,1], so g(r)>=b implies sigma(b)<=r^2.
from fractions import Fraction as F
def g(r): return F(3,2)*r**2-F(3,4)*r**4-r**3
def rho(b,den=100000):
    # smallest r=j/den with g(r)>=b (g increasing on the range used: r<=0.6)
    lo,hi=0,den*6//10
    assert g(F(hi,den))>=b
    while hi-lo>1:
        m=(lo+hi)//2
        if g(F(m,den))>=b: hi=m
        else: lo=m
    return F(hi,den)
def g_increasing():
    # g'(r)=3r-3r^3-3r^2=3r(1-r-r^2)>0 iff r<(sqrt5-1)/2=0.618
    return all(1-r-r*r>0 for r in [F(6,10)])
def step(l):
    b=l; tr=[]
    for j in range(3):
        r=rho(b); tr.append((float(b),float(r**2)))
        b=2*b+2*r**3          # b_{j+1} = 2 b_j + 2 log(1+s^1.5) <= 2b_j+2r^3
    r3=rho(b); tr.append((float(b),float(r3**2)))
    # s(2u;(6u)^3)<=r3^2 ; s(3u;(6u)^3)<=r3^3 ; s(4u;(6u)^3)<=r3^4 ; new loss<=1.5*r3^4
    return F(3,2)*r3**4, r3, tr
if __name__=="__main__":
    assert g_increasing()
    for l0 in (F(1,120),F(1,130),F(1,150),F(1,200)):
        l=l0; print("start l=1/%s"%(1/l0))
        for K in range(12):
            l1,r3,tr=step(l)
            l3=2*r3**3    # l_3(D)=2F(D,2D,2D,2D)-F((2D)^4) <= 2 log(1+s(D;(2D)^3)), D=3u*2^K
            print("  K=%d l=%.6f  b,s:"%(K,float(l)),["%.5f/%.5f"%x for x in tr]," next l<=%.6f  l_3(3*2^%d u)<=%.6f %s"%(float(l1),K,float(l3),"OK<=1/100" if l3<=F(1,100) else ""))
            assert l1<l
            if l3<=F(1,100): break
            l=l1
    # trace form: s(2u;(3u)^3)<=1/200 gives loss <= 1.5*log(1+1/200) <= 1.5/200
    print("1.5/200 <= 1/130:",F(3,400)<=F(1,130))
