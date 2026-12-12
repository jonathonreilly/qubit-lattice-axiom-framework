"""D-b scan: min over half-depths of the row-2178/2182 chain price with T=1, against optimistic c_max at 17/20.
Exact rationals. Interval certificate: P1 increasing, cmax increasing, so P1(a) > cmax(b) on [a,b]."""
from fractions import Fraction as F
import price_floor as pf
b=F(17,20); rlo=F(2040,9889)
def bess(bv):
    u=bv/12
    for k in (4,3,2,1): u=bv/(2*(k+1)+bv*u)
    return u
rhi=bess(b); rho0=F(2,3)*(1+b*b/24); kappa=2+F(7,10)*(1+rho0)
def cmax(x):
    h=4*rhi**6; ws=h+rho0*4*x**6; wu=h+4*x**6
    return ((x/rlo-1)+F(49,10)*ws+F(77,20)*wu)/kappa
P0={k:[None]*30 for k in range(3)}
F0={k:[pf.finite(k,i) if (k==0 and i<=28) or i<=23 else None for i in range(30)] for k in range(3)}
PA={k:[pf.paired(k,r) if r>=2 and ((k==0 and r<=29) or r<=24) else None for r in range(30)] for k in range(3)}
PK=[pf.peak(i) if 1<=i<=10 else 0 for i in range(30)]
def minprice(x,T=1):
    mon=[x**(2*i) for i in range(30)]
    def at(k,r): return 2*(sum(F0[k][i]*mon[i] for i in range(2,r))+PA[k][r]*mon[r]*T)
    U=min(at(0,r) for r in range(12,30))-48*mon[3]
    if 2*U>=1: return None
    best=None
    for rm in range(11,25):
        Z=at(1,rm)
        H=4*(sum(PK[i]*mon[i] for i in range(4,11))+sum(PA[1][i]*mon[i] for i in range(11,rm))+PA[1][rm]*mon[rm]*T)
        v=Z+U*(H+32*mon[3])/(1-2*U)
        if best is None or v<best: best=v
    bestc=None
    for rc in range(11,25):
        C=min(U,at(2,rc)-48*mon[3])
        J=min(U,2*(sum(min(F0[0][i]-(24 if i==3 else 0),PA[2][i])*mon[i] for i in range(2,rc))+PA[2][rc]*mon[rc]*T))
        v=(4*mon[2]-32*mon[3])*(C+2*U*J/(1-2*U))
        if bestc is None or v<bestc: bestc=v
    return best+bestc,U
if __name__=='__main__':
    a=F(2040,9889); n=0; worst=None; den=10**6
    import math
    grid=[]
    while True:
        r=minprice(a)
        if r is None: print('2U>=1 from x <=',float(a)); break
        p=r[0]
        # largest b on a 1e-6 lattice with cmax(b) < p
        lo=math.floor(a*den)+1; step=1<<14; bb=None
        k=lo
        if not cmax(F(k,den))<p: print('FAIL at',float(a),float(p),float(cmax(F(k,den)))); break
        while step:
            if cmax(F(k+step,den))<p: k+=step
            else: step//=2
        bb=F(k,den); m=float(p-cmax(a))
        if worst is None or m<worst[0]: worst=(m,float(a))
        grid.append((a,bb)); a=bb; n+=1
    print('intervals',n,'worst pointwise margin P1(a)-cmax(a)',worst,'last',float(a))
    open('grid.txt','w').write('\n'.join(f'{u.numerator}/{u.denominator} {v.numerator}/{v.denominator}' for u,v in grid))
    for xs in (21030,21050,21070,21100):
        x=F(xs,10**5); print(xs,float(minprice(x)[0]),float(minprice(x,0)[0]),float(cmax(x)))
