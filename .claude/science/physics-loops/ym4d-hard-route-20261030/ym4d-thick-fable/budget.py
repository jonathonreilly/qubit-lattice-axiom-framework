# Row 2150. Budget test T3 and the ceiling of "exact small supports + (ENT)-type tail" for (KP-site) at R = 1.
# Part 1 (exact, Fractions): certified lower bounds and the grid proof that the bound-sum exceeds a for every a.
# Part 2 (floats, guide only): how far exact enumeration would have to go, by coupling.
# Run: python3 -I -B budget.py
from fractions import Fraction as Fr
from math import factorial as f, exp
def I_lohi(beta,nu,terms=40):
    h=beta/2; s=Fr(0)
    for m in range(terms): s+=h**(2*m+nu)/(f(m)*f(m+nu))
    nxt=h**(2*terms+nu)/(f(terms)*f(terms+nu))
    return s,s+2*nxt
def r_lohi(beta,k):
    a,b=I_lohi(beta,k+1); c,d=I_lohi(beta,1)
    return a/d,b/c
def exp_lo(x,deg=14):   # x >= 0 rational
    return sum(x**j/f(j) for j in range(deg+1))
ROOT={8:32,12:432,14:1680,15:1680,19:7904,20:74080,21:122976,22:73216}   # clusters.out
def known_lo(beta):
    r=[None]+[r_lohi(beta,k)[0] for k in range(1,8)]
    zc=sum((n+1)**2*r[n]**6 for n in range(1,8))          # lower bound of the cube activity
    z12=4*r[1]**10                                        # lower bound of the two-cube activity (section 1.3)
    c={8:32*zc,12:432*z12,14:1680*zc**2,15:1680*zc**2}
    for k in (19,20,21,22): c[k]=ROOT[k]*zc**3
    return r,zc,c
def Llow(c,a): return sum(v*exp_lo(k*a) for k,v in c.items())
def tail_lo(r1,k0,a):
    # lower bound of the (ENT) bound-sum over even k >= k0: sum 3 (7/2)^(k-2) * 4 r1^(k-2) * e^(a k); None means divergent
    q=(Fr(7,2)*r1)**2*exp_lo(2*a)
    if q>=1: return None
    return 12*(Fr(7,2)*r1)**(k0-2)*exp_lo(k0*a)/(1-q)
print("PART 1 (exact rational lower bounds)")
for beta in (Fr(7,10),Fr(1)):
    r,zc,c=known_lo(beta)
    print("beta =",beta," r1 >= %.12f  zeta(cube) >= %.10e  32 zeta(cube) >= %.8f"%(float(r[1]),float(zc),float(32*zc)))
    for a in (Fr(1,20),Fr(2,25),Fr(1,10),Fr(1,8)):
        L=Llow(c,a)
        print("   a = %-5s L_low(a) >= %.6f   a - L_low(a) <= %.6f"%(a,float(L),float(a-L)))
beta=Fr(1); r,zc,c=known_lo(beta)
for k0 in (20,40,60):
    N=400; ok=True; worst=None
    for i in range(N):
        a_i=Fr(i,N)*Fr(1,5); a_next=Fr(i+1,N)*Fr(1,5)
        t=tail_lo(r[1],k0,a_i)
        if t is None: break
        Fv=Llow(c,a_i)+t
        m=Fv-a_next
        if worst is None or m<worst: worst=m
        if m<=0: ok=False
    # beyond the last grid point the tail diverges or a > 1/5; check a >= 1/5 separately: L_low alone
    big=Llow(c,Fr(1,5))+0
    print("beta = 1, k0 = %d: grid proof that L_low(a) + tail_low(a) > a on (0, a_div): %s (least margin %.4f); at a = 1/5 the tail is divergent: %s"%(k0,ok,float(worst),tail_lo(r[1],k0,Fr(1,5)) is None))
print()
print("PART 2 (floats, guide only)")
def fl(beta):
    r,zc,c=known_lo(Fr(beta).limit_denominator(1000))
    return float(r[1]),{k:float(v) for k,v in c.items()}
def closes(beta,k0,rate):
    r1,c=fl(beta); best=None
    for i in range(1,2000):
        a=i*1e-4
        q=(rate*r1*exp(a))**2
        if q>=1: break
        T=12*(rate*r1)**(k0-2)*exp(k0*a)/(1-q)
        L=sum(v*exp(k*a) for k,v in c.items())
        m=a-L-T
        if best is None or m>best[0]: best=(m,a)
    return best
for rate,name in ((3.5,"7/2 (row 2148, induced spheres)"),(11/3,"11/3 (all thin sheets, this row)")):
    print("growth constant",name)
    for beta in (0.7,0.75,0.8,0.85,0.9,1.0):
        need=None
        for k0 in range(16,400,2):
            m=closes(beta,k0,rate)
            if m and m[0]>0: need=(k0,m[1]); break
        print("   beta %.2f: least even k0 with L_known + tail <= a: %s"%(beta,need))
print("growth constant that would close with exact data through 19 sites (k0 = 20), beta = 1:")
for rate in (2.0,2.2,2.4,2.5,2.6,2.8,3.0):
    m=closes(1.0,20,rate); print("   rate %.1f: best margin %.5f at a = %.4f"%(rate,m[0],m[1]))
