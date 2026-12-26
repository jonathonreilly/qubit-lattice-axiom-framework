# One-loop flow of the "double face" model (beta_L = beta_T = infinity).  Target: SU(2)^Y / SU(2)_diag with the invariant
# metric K = beta(-Laplacian on Y).  At X = f(y) e_3, f of mean zero, C = K^{-1} on mean zero functions (beta drops out):
#   Ric(X,X) = -sum_{yy'} K C f f' + sum_y f^2 + 1/2 sum_{yy'} (Kf)(y) C(y,y')^2 (Kf)(y')
# (homogeneous space formula; the part of [X,E] along the diagonal enters with weight 1 instead of 1/2, which turns
#  sum f^2 (KC)(y,y) into sum f^2).  One loop: d K / d log(scale) = -Ric/(2 pi).
# Ric > 0: asymptotically free direction.  Ric < 0: the stiffness grows in the infrared.
import math
def green(A,B):
    E=lambda a,b: 4-2*math.cos(2*math.pi*a/A)-2*math.cos(2*math.pi*b/B)
    H=[[sum(math.cos(2*math.pi*b*y/B)/E(a,b) for b in range(B) if (a,b)!=(0,0)) for y in range(B)] for a in range(A)]
    return [[sum(math.cos(2*math.pi*a*x/A)*H[a][y] for a in range(A))/(A*B) for y in range(B)] for x in range(A)]
def ric(A,B,f):
    G=green(A,B); S=[(x,y) for x in range(A) for y in range(B)]
    L=lambda x,y: 4*f(x,y)-f((x+1)%A,y)-f((x-1)%A,y)-f(x,(y+1)%B)-f(x,(y-1)%B)
    g=lambda s,t: G[(s[0]-t[0])%A][(s[1]-t[1])%B]
    t1=0.0
    for s in S:
        t1-=4*G[0][0]*f(*s)**2
        for t in (((s[0]+1)%A,s[1]),((s[0]-1)%A,s[1]),(s[0],(s[1]+1)%B),(s[0],(s[1]-1)%B)): t1+=g(s,t)*f(*s)*f(*t)
    t2=sum(f(*s)**2 for s in S)
    lf={s:L(*s) for s in S}
    t3=0.5*sum(lf[s]*g(s,t)**2*lf[t] for s in S for t in S)
    k=sum(f(*s)*lf[s] for s in S)
    return t1+t2+t3,k
# test: Y = 2 x 1: quotient = SU(2) with a round metric; U = g1 g2^{-1}, X <-> 2 e_3, Ric = |2e_3|^2/2 = 2
r,k=ric(2,1,lambda x,y: 1-2*x); print("test Y=2x1: Ric = %.6f (expected 2)"%r)
for M in (4,8,16,32):
    r,k=ric(M,M,lambda x,y: math.cos(2*math.pi*x/M)); print("M=%2d lowest mode: Ric/|grad f|^2 = %+.4f"%(M,r/k))
r,k=ric(16,16,lambda x,y: (-1)**(x+y)); print("M=16 highest mode: Ric/|grad f|^2 = %+.4f"%(r/k))
