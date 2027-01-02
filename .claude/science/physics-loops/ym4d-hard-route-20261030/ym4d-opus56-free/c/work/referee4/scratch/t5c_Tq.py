# scaling of ||T_q||^2/(a^2 (1+log j)) for one group (m=1,+) with a FIXED profile phi(x)=Phi((x-c)/j), j=8,16,32,64
import math,time
pi=math.pi
def bump(t):
    if t<=0: return 0.0
    if t>=1: return 1.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); return a/(a+b)
def Phi(u): # support |u|<5/8, =1 for |u|<9/16*0.6 ; generic smooth, multiplied by something non symmetric
    r=lambda v:1-bump((abs(v)-.3)/(.62-.3))
    return r(u[0])*r(u[1])*(1+.5*math.sin(3*u[0]+1)*math.cos(2*u[1]))*.5
def run(j):
    t0=time.time()
    R=2*(5*j//8)+4
    c1=[[math.cos(2*pi*p*r/(16*j)) for r in range(R+1)] for p in range(j+1)]
    s1=[[math.sin(2*pi*p*r/(16*j)) for r in range(R+1)] for p in range(j+1)]
    G={}
    for r2 in range(R+1):
        c=[c1[p][r2] for p in range(j+1)]
        cum=[1.0]
        for p in range(1,j+1): cum.append(cum[-1]+2*c[p])
        tail=[0.0]*(j+2)
        for p in range(j,0,-1): tail[p]=tail[p+1]+2*c[p]*p**-3
        co=[p**-3*cum[p]+tail[p+1] if p else 0 for p in range(j+1)]
        for r1 in range(R+1):
            G[r1,r2]=(sum(c1[p][r1]*co[p] for p in range(1,j+1)),sum(s1[p][r1]*co[p] for p in range(1,j+1)))
    H=5*j//8+1
    pts=[(x,y) for x in range(-H,H+1) for y in range(-H,H+1)]
    phi={x:Phi((x[0]/j,x[1]/j)) for x in pts}
    # direct sum: T(e,l)=d d conj M ; edges by direction; use rows
    tot=0.0
    idx={x:i for i,x in enumerate(pts)}; n=len(pts); W=2*H+1
    ph=[phi[x] for x in pts]
    # M rows as real/imag lists
    import array
    def row(u):
        xu=pts[u]; pu=ph[u]
        if pu==0: return None
        re=[0.0]*n; im=[0.0]*n
        for v in range(n):
            pv=ph[v]
            if pv:
                xv=pts[v]; a=xu[0]-xv[0]; b=xu[1]-xv[1]
                g=G[abs(a),abs(b)]; re[v]=pu*pv*g[0]; im[v]=pu*pv*(g[1] if a>=0 else -g[1])
        return re,im
    rows={}
    nz=[u for u in range(n) if ph[u]]
    z=[0.0]*n
    def rw(u): 
        if ph[u]==0: return (z,z)
        if u not in rows: rows[u]=row(u)
        return rows[u]
    for u in range(n):
        x=pts[u]
        for (dx,dy) in ((1,0),(0,1)):
            y=(x[0]+dx,x[1]+dy)
            if y not in idx: continue
            v=idx[y]
            if ph[u]==0 and ph[v]==0: continue
            A=rw(u);B=rw(v)
            for k in (0,1):
                D=[p-q for p,q in zip(B[k],A[k])]
                # l in direction 0: index +W ; direction 1: +1
                tot+=sum((p-q)**2 for p,q in zip(D[W:],D))
                tot+=sum((D[i+1]-D[i])**2 for i in range(n-1) if (i+1)%W)
        # free memory of rows not needed any more
        if u-W-2 in rows: del rows[u-W-2]
    lam=j*sum(max(p1,abs(p2))**-3*math.sin(2*pi*p1/(16*j)) for p1 in range(1,j+1) for p2 in range(-j,j+1))
    print("j=%3d ||T_q||^2/a^2 = %.5f   /(1+log j) = %.5f    lambda_q=%.4f, lambda_q/(0.5 log j)=%.3f   %.0fs"%(j,tot,tot/(1+math.log(j)),lam,lam/(.5*math.log(j)),time.time()-t0),flush=True)
for j in (8,16,32,48): run(j)
