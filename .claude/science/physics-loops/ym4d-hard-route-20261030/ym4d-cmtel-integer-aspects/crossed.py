# Check (exact rationals, coarse sheet family with kappa copies) the crossed reading of each aligned term:
# Z_{m,m}(D;Sigma3) = 1/4 sum_{m'_perp} sum_{chi': chi'_s=1} (-1)^{chi'_perp . mtilde} Z'_{chi',(1,m'_perp)}(2D; (D,2D,2D))
# with the frame obtained by exchanging old time 0 with an old axis i having m_i=1.
# Then test the fusion ratio K_F = S_odd/theta2 where S_odd = Lambda^{-1} sum_{chi_s=m_s=1} Z(2D;Sigma2).
from fractions import Fraction as Fr
import itertools
B3=list(itertools.product((0,1),repeat=3))
def pl(a,b): return (min(a,b),max(a,b))
def F(n,L,u,kappa):
    val=Fr(1)
    for p in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
        r,s=[x for x in range(4) if x not in p]
        val*=(1+(-1)**n.get(p,0)*u**(L[p[0]]*L[p[1]]))**(kappa*L[r]*L[s])
    return val
def nbits(t,sp,k,m):
    # frame: time axis t, spatial axes sp=(b,c,d); k_b in plane (t,b); m_b in plane complementary to b among spatial
    n={}
    for idx,b in enumerate(sp):
        n[pl(t,b)]=k[idx]
        o=[x for x in sp if x!=b]
        n[pl(o[0],o[1])]=m[idx]
    return n
def Zf(chi,m,L,u,kappa,t,sp):
    return sum((-1)**sum(a*b for a,b in zip(k,chi))*F(nbits(t,sp,k,m),L,u,kappa) for k in B3)/8
def top(L,u,kappa,t):
    val=Fr(1)
    sp=[x for x in range(4) if x!=t]
    for a,b in itertools.combinations(sp,2):
        c=[x for x in sp if x not in (a,b)][0]
        val*=(1+u**(L[a]*L[b]))**(kappa*L[t]*L[c])
    return val
for kappa in (1,2,16):
    u=Fr(1,300) if kappa==1 else Fr(1,2000)
    L=(1,2,2,2)   # old frame: time axis 0 length 1 (=D), spatial 2D each (coarse units)
    Lam=top(L,u,kappa,0)
    ok=True
    for m in B3:
        if m==(0,0,0): continue
        lhs=Zf(m,m,L,u,kappa,0,(1,2,3))
        i=[q for q in range(3) if m[q]==1][0]+1     # old axis with m_i=1
        # new frame: time = old axis i (length 2D), spatial = (0, the other two old axes); short axis s = old 0
        others=[q for q in (1,2,3) if q!=i]
        sp=(0,others[0],others[1])
        # mtilde: old magnetic bits on the other two axes become new temporal twists; record their positions
        rhs=Fr(0)
        for mp in itertools.product((0,1),repeat=2):
            for chp in itertools.product((0,1),repeat=2):
                chi=(1,)+chp; mm=(1,)+mp
                # new temporal twist on new spatial axis b=others[x] is in plane (i,others[x]); old plane (i,others[x]) is old magnetic bit for old axis complementary
                # sign: old m bit for old axis c (plane complementary to c among 1,2,3) = new temporal twist on plane (i,b) where {i,b,c}={1,2,3}
                sgn=1
                for x,b in enumerate(others):
                    c=[q for q in (1,2,3) if q not in (i,b)][0]
                    if m[c-1]==1 and chp[x]==1: sgn=-sgn
                rhs+=sgn*Zf(chi,mm,L,u,kappa,i,sp)
        rhs/=4
        ok = ok and (lhs==rhs)
    # fusion ratio on Sigma2-shaped crossed box, frame time=axis1 (len 2), spatial (0,2,3) = (1,2,2)
    S=sum(Zf((1,)+chp,(1,)+mp,L,u,kappa,1,(0,2,3)) for mp in itertools.product((0,1),repeat=2) for chp in itertools.product((0,1),repeat=2))/Lam
    # theta2 at time D: box time 1, spatial (2,2,1)
    L2=(1,2,2,1); th2=Zf((0,0,0),(0,0,0),L2,u,kappa,0,(1,2,3))/top(L2,u,kappa,0)-1
    A=sum(Zf(m,m,L,u,kappa,0,(1,2,3)) for m in B3 if m!=(0,0,0))/Lam
    print('kappa',kappa,'crossed identity exact for all 7 m:',ok,' S_odd/theta2 = %.4f  A/theta2 = %.4f  (7/4)S_odd/A = %.3f'%(float(S/th2),float(A/th2),float(Fr(7,4)*S/A)))
