# Solvable check of the objection to OL97c (sweepH.md, section 3, point a).
# Ring of N planar rotors, V = -beta * sum cos(D_i), D_i = angle difference of neighbours. "Time" = position on the ring.
# (1) lam: exact upper bound (Rayleigh quotient, no sampling) for the slowest rate of the Langevin generator,
#     from u = sum f(D_i), f = smoothed sawtooth, so u is close to 2 pi * (winding number).
# (2) The analogue of OL97c (4) with the field A = gradient of the slowest mode needs lam >= T*(cosh h - 1).
#     At the barrier (one D_i = pi) the unstable direction is antisymmetric with ratio x = 1/3 between neighbours,
#     which gives T = (14/9) beta (harmonic approximation at the barrier, not exact).
# (3) hmax: largest h allowed by (1)+(2);  htrue: exact decay rate -log(I1/I0) of the correlations on a long chain.
import math
def run(beta,N,delta,M=720):
    xs=[-math.pi+2*math.pi*(k+0.5)/M for k in range(M)]
    w=[math.exp(beta*(math.cos(x)-1)) for x in xs]
    a=math.pi-delta
    def f(x):  return x if abs(x)<=a else math.copysign(a*(math.pi-abs(x))/delta,x)
    def fp(x): return 1.0 if abs(x)<=a else -a/delta
    K=min(60,int(12*math.sqrt(beta))+12)
    def co(g):
        r=[]
        for n in range(-K,K+1):
            c=sum(g(x)*ww*math.cos(n*x) for x,ww in zip(xs,w))/M
            s=-sum(g(x)*ww*math.sin(n*x) for x,ww in zip(xs,w))/M
            r.append(complex(c,s))
        return r
    c1=co(lambda x:1.0); cf=co(f); cf2=co(lambda x:f(x)**2); cp=co(fp); cp2=co(lambda x:fp(x)**2)
    Z=sum(z**N for z in c1).real
    E1=lambda g:sum(z**(N-1)*y for z,y in zip(c1,g)).real/Z
    E2=lambda g,h:sum(z**(N-2)*y*v for z,y,v in zip(c1,g,h)).real/Z
    grad=2*N*(E1(cp2)-E2(cp,cp))
    var=N*E1(cf2)+N*(N-1)*E2(cf,cf)-(N*E1(cf))**2
    return grad/var,-math.log(c1[K+1].real/c1[K].real),var
# check of the barrier numbers on a finite path of 2n sites with one reversed bond (power iteration)
def barrier(n=40):
    N=2*n
    def H(v):
        r=[0.0]*N
        for j in range(N-1):
            s=-1.0 if j==n-1 else 1.0
            d=v[j+1]-v[j]; r[j]-=s*d; r[j+1]+=s*d
        return r
    v=[(-1.0 if j<n else 1.0)*0.5**abs(j-n+0.5) for j in range(N)]
    for _ in range(2000):
        h=H(v); v=[5*x-y for x,y in zip(v,h)]; m=math.sqrt(sum(x*x for x in v)); v=[x/m for x in v]
    h=H(v); ev=sum(x*y for x,y in zip(v,h))
    t=sum(2*(-1.0 if j==n-1 else 1.0)*v[j]*v[j+1] for j in range(N-1))
    return ev,t
print("barrier: unstable eigenvalue/beta %.6f (exact -4/3), T/beta %.6f (exact 14/9)"%barrier())
for beta in (3,4,5,6,8,10):
    N=int(12*beta)
    lam,d=min((run(beta,N,d)[0],d) for d in (0.3,0.5,0.7,0.9,1.1))
    lam,htrue,var=run(beta,N,d)
    hmax=math.acosh(1+lam/(14/9*beta))
    print("beta %4.1f ring %3d  slowest rate <= %.2e  test can hold only for h <= %.5f  true decay rate %.4f  Var(winding) %.3f"%(beta,N,lam,hmax,htrue,var/(2*math.pi)**2))
