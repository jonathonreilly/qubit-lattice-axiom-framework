# 60-digit recomputation of single cases of ising_doubling.c (decimal module only)
from decimal import Decimal as D, getcontext
import sys
getcontext().prec=60
PI=D("3.14159265358979323846264338327950288419716939937510582097494459")
def cos(x):
    x=x%(2*PI); t=D(1); s=D(1); n=0
    while abs(t)>D(10)**-65:
        n+=2; t=-t*x*x/((n-1)*n); s+=t
    return s
def parts(M,N,K):
    e=(2*K).exp(); c=((e+1/e)/2)**2; s=(e-1/e)/2
    def Q(s1,s2):
        p=D(1)
        cs=[cos(2*PI*(q+D(s2)/2)/N) for q in range(N)]
        for i in range(M):
            cp=cos(2*PI*(i+D(s1)/2)/M)
            for q in range(N):
                p*= (1-s)**2 if (not s1 and not s2 and i==0 and q==0) else c-s*(cp+cs[q])
        return p.sqrt()*D(2)**(M*N)
    q00,q01,q10,q11=Q(0,0),Q(0,1),Q(1,0),Q(1,1)
    a = q00 if s>1 else -q00
    return (a+q01+q10+q11)/2, (-a+q01-q10+q11)/2, (-a-q01+q10+q11)/2
def M(a,b,K):
    z00,z10,z01=parts(a,b,K); return max(((z00+z10)/2).ln(),((z00+z01)/2).ln())
def case(K,a,b,ax):
    K=D(K); d=lambda x,y,n:(x*n,y) if ax==1 else (x,y*n)
    m1,m2,m4=M(a,b,K),M(*d(a,b,2),K),M(*d(a,b,4),K)
    z,z2=2*m1-m2,2*m2-m4
    print(f"K={K} x=({a},{b}) axis {ax}: a={float(z):.6e} a'={float(z2):.6e} ratio={float(z2/z**2):.6f}")
for arg in sys.argv[1:]:
    K,a,b,ax=arg.split(","); case(K,int(a),int(b),int(ax))
