# GUIDE for Theorem 8: ring of N sites (D=1), h = sum -(s/2) d^2/dphi_x^2 - j sum phi_x phi_{x+1}, phi in [-pi/2,pi/2], Dirichlet.
# Tests: F = s/2, 1/chi(j1)-1/chi(j2) <= 2D(j2-j1), gap <= sqrt(s/chi), infrared bounds chi(k)<=1/(j eps(k)), S(k)<=.5 sqrt(s/(j eps(k))),
# <phi^2> increasing, concavity of the magnetisation (GHS).
from math import pi, sqrt, cos, sin
N=4; K=6; s=1.0
dim=K**N
def me(m,n):            # <m|phi|n>, m,n>=1
    if (m+n)%2==0: return 0.0
    return -8.0*m*n/(pi*(m*m-n*n)**2)
nz=[[ (n,me(m+1,n+1)) for n in range(K) if me(m+1,n+1)!=0.0] for m in range(K)]
st=[K**x for x in range(N)]
dg=[(s/2)*sum((((i//st[x])%K)+1)**2-1 for x in range(N)) for i in range(dim)]
def ap(x,v):            # phi_x v
    S=st[x]; w=[0.0]*dim
    for i in range(dim):
        d=(i//S)%K; b=i-d*S; t=0.0
        for n,c in nz[d]: t+=c*v[b+n*S]
        w[i]=t
    return w
def H(v,j,h=0.0):
    ph=[ap(x,v) for x in range(N)]
    w=[dg[i]*v[i] for i in range(dim)]
    if j:
        # sum phi_x phi_{x+1} v = sum_x phi_x (phi_{x+1} v)
        for x in range(N):
            z=ap(x,ph[(x+1)%N]); w=[a-j*b for a,b in zip(w,z)]
    if h:
        for x in range(N): w=[a-h*b for a,b in zip(w,ph[x])]
    return w
dot=lambda a,b: sum(x*y for x,y in zip(a,b))
def tri_low(al,be,k):   # k-th lowest eigenvalue by bisection
    def cnt(x):
        c=0; q=al[0]-x
        if q<0: c+=1
        for i in range(1,len(al)):
            q=al[i]-x-be[i-1]**2/(q if q!=0 else 1e-300)
            if q<0: c+=1
        return c
    lo=min(al)-2*max(map(abs,be))-1; hi=max(al)+2*max(map(abs,be))+1
    for _ in range(100):
        m=(lo+hi)/2
        if cnt(m)>=k: hi=m
        else: lo=m
    return (lo+hi)/2
def lanczos(v0,j,h=0.0,m=60,orth=None):
    v=v0[:]; 
    if orth: c=dot(v,orth); v=[a-c*b for a,b in zip(v,orth)]
    n=sqrt(dot(v,v)); v=[a/n for a in v]; V=[v]; al=[];be=[]
    for k in range(m):
        w=H(V[-1],j,h); a=dot(w,V[-1]); al.append(a)
        for _pass in (1,2,3):            # repeated reorthogonalisation; one pass is not enough when the Krylov space is exhausted
            for q in V+([orth] if orth else []):
                c=dot(w,q); w=[x-c*y for x,y in zip(w,q)]
        b=sqrt(dot(w,w))
        if b<1e-7 or k==m-1: break
        be.append(b); V.append([x/b for x in w])
    return al,be[:len(al)-1],V
def ground(j,h=0.0):
    v=[1.0/(1+dg[i]) for i in range(dim)]
    al,be,V=lanczos(v,j,h,45)
    E=tri_low(al,be,1)
    # eigenvector of the tridiagonal matrix by recursion with inverse iteration
    n=len(al); y=[1.0]*n
    for _ in range(4):
        d=[a-E-1e-9 for a in al]; r=y[:]; e=be[:]
        # Gaussian elimination
        c=d[:]; 
        for i in range(1,n):
            f=e[i-1]/c[i-1]; c[i]-=f*e[i-1]; r[i]-=f*r[i-1]
        z=[0.0]*n; z[-1]=r[-1]/c[-1]
        for i in range(n-2,-1,-1): z[i]=(r[i]-e[i]*z[i+1])/c[i]
        q=sqrt(dot(z,z)); y=[a/q for a in z]
    g=[0.0]*dim
    for k in range(n): g=[a+y[k]*b for a,b in zip(g,V[k])]
    q=sqrt(dot(g,g)); return E,[a/q for a in g]
def resp(E,g,b,j,it=80):  # solve (H-E)y=b, b orth g, conjugate gradients
    c=dot(b,g); b=[x-c*y for x,y in zip(b,g)]
    y=[0.0]*dim; r=b[:]; p=r[:]; rr=dot(r,r)
    for _ in range(it):
        Ap=[x-E*z for x,z in zip(H(p,j),p)]; a=rr/dot(p,Ap)
        y=[x+a*z for x,z in zip(y,p)]; r=[x-a*z for x,z in zip(r,Ap)]
        c=dot(r,g); r=[x-c*z for x,z in zip(r,g)]
        rn=dot(r,r)
        if rn<1e-22: break
        p=[x+rn/rr*z for x,z in zip(r,p)]; rr=rn
    return y
rows=[]
for j in (0.0,0.15,0.3,0.45,0.6,0.8,1.0):
    E,g=ground(j)
    ph=[ap(x,g) for x in range(N)]
    out=[]
    for k in (0,2):                       # momentum 0 and pi (real)
        f=[sum((1 if (k==0 or x%2==0) else -1)*ph[x][i] for x in range(N))/sqrt(N) for i in range(dim)]
        S=dot(f,f); y=resp(E,g,f,j); chi=2*dot(f,y)
        F=dot(f,H(f,j))-E*S
        out.append((S,chi,F))
    al,be,_=lanczos(out and [sum(ph[x][i] for x in range(N)) for i in range(dim)],j,0.0,45,orth=g)
    gap=tri_low(al,be,1)-E
    ph2=dot(ph[0],ph[0])
    rows.append((j,out[0][1]))
    ok1= gap<=sqrt(s/out[0][1])+1e-9
    ok2= j==0 or (out[1][1]<=1/(4*j)+1e-9 and out[1][0]<=0.5*sqrt(s/(4*j))+1e-9)
    if j==0: assert abs(gap-1.5*s)<1e-6, gap      # exact value at j=0: (s/2)(4-1)
    print("j=%.2f gap=%.4f sqrt(s/chi)=%.4f %s | F=%.4f | chi(pi)=%.4f S(pi)=%.4f IR %s | <phi^2>=%.5f chi(0)=%.4f"%(j,gap,sqrt(s/out[0][1]),ok1,out[0][2],out[1][1],out[1][0],ok2,ph2,out[0][1]))
print("1/chi(j1)-1/chi(j2) <= 2(j2-j1):",all(1/a[1]-1/b[1]<=2*(b[0]-a[0])+1e-9 for a,b in zip(rows,rows[1:])),[round((1/a[1]-1/b[1])/(2*(b[0]-a[0])),3) for a,b in zip(rows,rows[1:])])
# GHS: magnetisation concave in h
j=0.45; ms=[]
for h in (0.0,0.1,0.2,0.3,0.4,0.6):
    E,g=ground(j,h); ms.append((h,dot(g,ap(0,g))))
sl=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(ms,ms[1:])]
print("magnetisation slopes (must decrease):",[round(x,4) for x in sl],all(x>=y-1e-9 for x,y in zip(sl,sl[1:])))
