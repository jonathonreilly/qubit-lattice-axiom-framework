"""XR42. Rational checks of the reflection, row count and endpoint powers."""
from fractions import Fraction as F
from itertools import product


def reflection():
    # Unit quaternions in a fixed complex plane. Use conditional centering.
    one = (F(1), F(0))
    q = [one, (F(3,5), F(4,5)), (F(0), F(-1))]
    laws = [(F(1,2), F(1,3), F(1,6)), (F(1,6), F(1,3), F(1,2))]
    def sq(x, y):
        return sum((i-j)**2 for i,j in zip(x,y))
    for p in laws:
        mu = tuple(sum(w*x for w,x in zip(p,c)) for c in zip(*q))
        single = sum(w*sq(x,one) for w,x in zip(p,q))
        double = sum(a*b*sq(x,y) for (a,x),(b,y) in product(zip(p,q), repeat=2))
        assert double == 2*(single-sq(mu,one)) < 2*single
    # Two equally likely opposite small angles. Fourth moments approach factor 8.
    a = F(1,8)
    x,y = (1-a*a)/(1+a*a), 2*a/(1+a*a)
    ratio = F(1,2)*sq((x,y),(x,-y))**2/sq((x,y),one)**2
    assert 4 < ratio < 8
    print("conditional chord identity and fourth-moment adverse ratio", ratio)


def seam():
    # A full radius-h cube about a fixed offset, with neighborhood +/- 1.
    # The side for a translate depends only on the displacement.
    for h in (4,8,16):
        base = (64*h)//3
        def side(z):
            lo,hi=base+z-1,base+z+1
            return 1 << (lo^hi).bit_length()
        previous=0
        for r in (1,2,4,8,16):
            if r>h:
                continue
            # Exact histogram of max of four one-coordinate common sides.
            counts = [side(z) for z in range(-r,r+1)]
            assert max(counts)<=16*r
            prev=0
            square_upper=0
            for t in sorted(set(counts)):
                num=sum(x<=t for x in counts)**4
                square_upper+=(num-prev)*(1 << ((t.bit_length())//2))
                prev=num
            # For t>=4, there are <=2(4r/t+2) bad residues in one coordinate
            # at a seam of spacing t/2. Use the actual integer endpoint bound.
            cap=0
            t=4
            while t<=16*r:
                bad=2*(4*r//t+2)
                cap+=4*bad*(2*r+1)**3*(1 << ((t.bit_length())//2))
                t*=2
            assert prev==(2*r+1)**4 and square_upper<=cap
            previous+=F(square_upper,r**3)
        assert previous>0
    print("translated centered seam counts through h=16")


def powers():
    a=F(30,29)
    half=F(1,2)
    b=1-F(7,5)*a
    B=2-2*a
    R=3*a/4
    G=max(R/2,2*R-a)
    h=F(9,20)
    box=[1-2*a,b+1+R-2*a,2*b+1+2*R-2*a,b+half+2*R-2*a,
         2*b+2*R-a,2*b,2*b+2*R+2*G-2*a,2-2*a,R-1-a,b+a/8]
    row=[2-2*a,1+half+B-2*a,1+2*B-a,2*B,1+2*B+2*G-2*a,
         1+half-2*a,-half-a,1+half+B-a-h,1+half+h-2*a,h-a/2]
    assert max(box+row)<0
    tight=[2+b-a-a/2,2+b+a/2-2*a]
    assert tight==[0,0]
    assert F(3,2)*h-a/2>0
    assert 4-F(37,10)*a>0
    assert 3-F(29,10)*(a-F(1,10000))>0
    # Powers in lambda for the final chart cell.
    M=1/a
    d=F(63,100)
    bd=max(d/2,d-F(2,5))-1
    Bd=max(d/2,d+M-1)-1
    frame=[2*M-1-3*d/2,2*M-F(7,5)-d]
    assert frame==[F(-7,600),F(-29,300)]
    assert bd==F(-137,200) and Bd==F(-121,300)
    frame += [Bd,Bd+F(1,6),d/2-F(1,3),2*M+bd-F(4,3),
              F(-1,12),2*M-2,Bd+F(1,3)]
    # Powers in M for the comparison on balls and the curl.
    L=F(85,100)
    r=F(78,100)
    s=F(49,100)
    chart=[F(101,100)-a+F(2,100),1-F(60,50),2-F(110,50),
           L*F(6,5)-a,2*(1-L)+max(half,1-F(2,5)*a)-a,
           2*r-7*a/4,2*r+1-5*a/2,1-2*L+F(58,100),
           1-7*a/4+F(58,100),2-5*a/2+F(58,100),
           2*s-a,s-a/2,s+1-3*a/2,1-a,2-2*s-a]
    assert max(frame+chart)<0
    print("largest strict powers, box and row (m), cell (lambda), chart (M)",
          max(box),max(row),max(frame),max(chart))
    print("both box residuals critical at",a,"with failure of both coarser prices")


def spectra():
    # Unit gamma law of shape 20, shifted by a mass, or with a static bit.
    step=3
    def laplace(t):
        return F(1,(1+t)**20)
    def ratio(t, mass=1, static=0):
        def c(k):
            return static+F(1,mass**k)*laplace(k)
        return c(t+step)/c(t)
    assert ratio(10000)>F(99,100)>ratio(5)
    assert ratio(10000,2)<F(1,2**step)<F(99,100)<ratio(10000,2,F(1,10**20))
    print("late ratio > .99 for gamma or static, < 1/8 after positive shift alone")


if __name__=="__main__":
    reflection()
    seam()
    powers()
    spectra()
