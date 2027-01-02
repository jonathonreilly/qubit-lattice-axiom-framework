# Free energies per site of the hot branch (integrating e from b=0) and of the cold branch (from b=infinity,
# where Z is known: Gaussian integral over 3(N-1)^2 modes times the volume of the flat orbit k(x)h(y)), N=L^2.
# ln Z_as(b) = 4N^2 b -(N-1)^2[ln(2pi^2)-(3/2)ln(2pi/b)] +3(N-1)lnN -3(N-1) sum_{p!=0} ln lam(p)
import sys,glob,re
from math import *
def lnZas(L,b):
    N=L*L; s=0.0
    for i in range(L):
        for j in range(L):
            if i or j: s+=log(4-2*cos(2*pi*i/L)-2*cos(2*pi*j/L))
    return 4*N*N*b-(N-1)**2*(log(2*pi*pi)-1.5*log(2*pi/b))+3*(N-1)*log(N)-3*(N-1)*s
def spline(xs,ys):                      # natural-ish cubic spline (not-a-knot replaced by quadratic end condition)
    n=len(xs); h=[xs[i+1]-xs[i] for i in range(n-1)]
    A=[[0.0]*n for _ in range(n)]; B=[0.0]*n
    A[0][0]=1;A[0][1]=-1;A[-1][-1]=1;A[-1][-2]=-1
    for i in range(1,n-1):
        A[i][i-1]=h[i-1];A[i][i]=2*(h[i-1]+h[i]);A[i][i+1]=h[i];B[i]=6*((ys[i+1]-ys[i])/h[i]-(ys[i]-ys[i-1])/h[i-1])
    for i in range(n):                  # gauss
        p=max(range(i,n),key=lambda r:abs(A[r][i])); A[i],A[p]=A[p],A[i]; B[i],B[p]=B[p],B[i]
        for r in range(i+1,n):
            f=A[r][i]/A[i][i]
            if f:
                for c in range(i,n): A[r][c]-=f*A[i][c]
                B[r]-=f*B[i]
    M=[0.0]*n
    for i in range(n-1,-1,-1): M[i]=(B[i]-sum(A[i][c]*M[c] for c in range(i+1,n)))/A[i][i]
    def f(x):
        i=0
        while i<n-2 and x>xs[i+1]: i+=1
        t=xs[i+1]-x; u=x-xs[i]
        return M[i]*t**3/(6*h[i])+M[i+1]*u**3/(6*h[i])+(ys[i]/h[i]-M[i]*h[i]/6)*t+(ys[i+1]/h[i]-M[i+1]*h[i]/6)*u
    return f
def integ(f,a,b,n=2000):
    h=(b-a)/n; return h*(0.5*f(a)+0.5*f(b)+sum(f(a+i*h) for i in range(1,n)))
data={}
for fn in sys.argv[2:]:
    for l in open(fn):
        m=re.match(r"L (\d+) b (\S+) (hot|cold) .* e (\S+) \+- (\S+)",l)
        if m:
            L,b,st,e,er=int(m[1]),float(m[2]),m[3],float(m[4]),float(m[5]); data.setdefault((L,b),[]).append((e,er,st))
L=int(sys.argv[1]); N=L*L; thr=0.43
lo={0.0:0.0}; up={}
for (l,b),v in data.items():
    if l!=L: continue
    for e,er,st in v:
        if er>0.0006 or e>0.999: continue           # skip runs that tunnelled
        if e<thr and b<1.06: lo.setdefault(b,[]).append(e)
        elif e>=thr: up.setdefault(b,[]).append(e)
lo={b:(sum(v)/len(v) if v else 0.0) for b,v in lo.items() if v!=0.0} | {0.0:0.0}
up={b:sum(v)/len(v) for b,v in up.items()}
bl=sorted(lo); fl=spline(bl,[lo[b] for b in bl])
# cold: r(b)=e-1+(3/8)(1-1/N)^2/b ; F(t)=r/t^2,t=1/b
ts=sorted(1/b for b in up); F=[(up[b]-1+0.375*(1-1/N)**2/b)*b*b for b in sorted(up,reverse=True)]
f0=F[0]+(F[1]-F[0])*(0-ts[0])/(ts[1]-ts[0]); fF=spline([0.0]+ts,[f0]+F)
print("L",L,"hot branch points",len(bl),"up to b",bl[-1],"; cold branch points",len(ts),"down to b",1/ts[-1])
def D(b): # (ln Z_cold - ln Z_hot)/N^2
    return (lnZas(L,b)/N**2-4*integ(fF,0,1/b))-4*integ(fl,0,b)
for b in [0.90,0.92,0.94,0.95,0.96,0.98,0.99,1.0,1.01,1.02,1.03,1.04]:
    if 1/ts[-1]-0.012<=b<=bl[-1]+0.012: print("  b %.3f  (lnZcold-lnZhot)/L^4 = %+.5f   e_hot %.4f e_cold %.4f"%(b,D(b),fl(b),1-0.375*(1-1/N)**2/b+fF(1/b)/b/b))
a,c=max(1/ts[-1],0.80),min(bl[-1],1.06)
if a>c: a,c=c,a
a-=0.02;c+=0.02
if D(a)*D(c)<0:
    for _ in range(40):
        m=(a+c)/2
        if D(a)*D(m)<=0:c=m
        else:a=m
    b=(a+c)/2; print("  equal free energy at b_c(%d) = %.4f ; e_hot %.4f e_cold %.4f jump %.4f"%(L,b,fl(b),1-0.375*(1-1/N)**2/b+fF(1/b)/b/b,1-0.375*(1-1/N)**2/b+fF(1/b)/b/b-fl(b)))
