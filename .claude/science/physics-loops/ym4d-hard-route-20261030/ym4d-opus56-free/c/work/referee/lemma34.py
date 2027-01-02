import math, cmath, random
random.seed(3)
# ---- bond inequality with complex rotation
def mm(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def e(xi,z):
    # exp(i z xi.sigma/2), z complex
    n=math.sqrt(sum(x*x for x in xi))
    if n==0: return [[1,0],[0,1]]
    c=cmath.cos(z*n/2); s=1j*cmath.sin(z*n/2)/n
    a,b,d=xi
    return [[c+s*d,s*(a-1j*b)],[s*(a+1j*b),c-s*d]]
def rnd():
    q=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in q)); q=[x/n for x in q]
    return [[q[0]+1j*q[3],1j*q[1]+q[2]],[1j*q[1]-q[2],q[0]-1j*q[3]]]
htr=lambda A:(A[0][0]+A[1][1])/2
worst=-1; worst2=-1
for _ in range(200000):
    X=[random.gauss(0,1) for _ in range(6)]; n=math.sqrt(sum(x*x for x in X)); X=[x/n for x in X]
    xi,xp=X[:3],X[3:]
    u=random.uniform(-3,3); v=random.uniform(-1,1)
    Y,Yp=rnd(),rnd()
    d=u+1j*v
    val=htr(mm(mm(mm(e(xi,d),Y),e(xp,-d)),Yp)).real
    ref=htr(mm(mm(mm(e(xi,u),Y),e(xp,-u)),Yp)).real
    nx=math.sqrt(sum(x*x for x in xi)); np=math.sqrt(sum(x*x for x in xp))
    worst=max(worst,val-ref-(math.cosh(v*(nx+np)/2)-1)); worst2=max(worst2,(val-ref)/(v*v+1e-300))
print("max [Re - ref - (cosh-1)] =",worst,"  max (Re-ref)/v^2 =",worst2)
# ---- energy of the cut-off function
def energy(a,n,j):
    lo,hi=(a+1,2*a) if j==1 else (2*a+1,3*a)
    xm,xp=lo-.5,hi+.5
    def F(x,y):
        th=(math.atan2(xp-x,y)-math.atan2(xm-x,y))/math.pi
        dx=max(xm-x,0,x-xp); dist=math.hypot(dx,y)
        return th*max(0.0,1-2/a*dist)
    f={(t,x):-F(x,n-t+.5) for t in range(1,n+1) for x in range(1,4*a+1)}
    bad=max(max(abs(f[(1,x)]) for x in range(1,4*a+1)),max(abs(f[(t,1)]) for t in range(1,n+1)),max(abs(f[(t,4*a)]) for t in range(1,n+1)))
    E=0; tw=0
    for t in range(1,n+1):
        for x in range(1,4*a+1):
            if x<4*a: E+=(f[(t,x+1)]-f[(t,x)])**2
            if t<n: E+=(f[(t+1,x)]-f[(t,x)])**2
    for x in range(1,4*a+1):
        tw+=((1 if lo<=x<=hi else 0)+f[(n,x)])**2
    return bad,E,tw
for a in (8,16,32,64,128):
    for n in (a,2*a):
        b,E,tw=energy(a,n,1)
        if n==a or a<=32: print("a",a,"n",n,"boundary value",b,"E untwisted",round(E,4),"twisted",round(tw,4),"total/log a",round((E+tw)/math.log(a),4))
print("j=2:",energy(16,16,2))
