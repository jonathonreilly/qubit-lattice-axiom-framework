# total T (all squares + overlaps + two-site functions f_e) and exact check Q = -i lambda h on every edge of E_Q
import math, sys, time
src=open('t5_family.py').read().split("for s,doT in")[0]
exec(src)
def G_table(j,R):
    tab=[[complex(math.cos(2*pi*p*r/(16*j)),math.sin(2*pi*p*r/(16*j))) for r in range(-R,R+1)] for p in range(-j,j+1)]
    G={}
    for r2 in range(-R,R+1):
        c=[tab[p+j][r2+R].real for p in range(0,j+1)]
        cum=[c[0]]
        for p in range(1,j+1): cum.append(cum[-1]+2*c[p])
        tail=[0.0]*(j+2)
        for p in range(j,0,-1): tail[p]=tail[p+1]+2*c[p]*p**-3
        co=[p**-3*cum[p]+tail[p+1] if p else 0 for p in range(j+1)]
        for r1 in range(-R,R+1): G[r1,r2]=sum(tab[p+j][r1+R]*co[p] for p in range(1,j+1))
    return G
def total(s):
    t0=time.time(); lam=math.log(s)
    allq=small_whitney(s); used=[q for q in allq if q[2]>=8]
    Psi={}
    for q in allq:
        X,Y,j=q; r=j/16+1e-9
        for a in range(math.ceil(X-r),math.floor(X+j+r)+1):
            for b in range(math.ceil(Y-r),math.floor(Y+j+r)+1):
                v=psi(q,(a,b))
                if v: Psi[(a,b)]=Psi.get((a,b),0)+v
    M={}
    Gc={}
    for q in used:
        X,Y,j=q; j=int(j); R=j+2*(j//8)+4
        if j not in Gc: Gc[j]=G_table(j,R)
        G=Gc[j]
        lamq=j*sum((max(abs(p1),abs(p2)))**-3*math.sin(2*pi*p1/(16*j)) for p1 in range(1,j+1) for p2 in range(-j,j+1))
        a=lam*j/(lamq*s)
        pts=[]
        for x in range(int(X)-j//8-1,int(X)+j+j//8+2):
            for y in range(int(Y)-j//8-1,int(Y)+j+j//8+2):
                c=chi(q,(x,y))
                if c:
                    t=psi(q,(x,y))/Psi[(x,y)]
                    g0=t*df(0,(x/s,y/s)); g1=t*df(1,(x/s,y/s))
                    pts.append((x,y,.5*(c+g0),.5*(c-g0),.5*(c+g1),.5*(c-g1)))
        for (x,y,a0,b0,a1,b1) in pts:
            row=M.setdefault((x,y),{})
            for (u,v,c0,d0,c1,d1) in pts:
                g=G[x-u,y-v]; g1=G[y-v,x-u]
                row[u,v]=row.get((u,v),0)+a*complex((a0*c0+b0*d0)*g.real+(a1*c1+b1*d1)*g1.real,(a0*c0-b0*d0)*g.imag+(a1*c1-b1*d1)*g1.imag)
    def h_of(x,y): return f((y[0]/s,y[1]/s))-f((x[0]/s,x[1]/s))
    E=[]
    for x0 in range(s+1):
        for x1 in range(s+1):
            for i in (0,1):
                x=(x0,x1); y=(x0+(i==0),x1+(i==1))
                if y[0]>s or y[1]>s: continue
                bd=lambda p: p[0] in (0,s) or p[1] in (0,s)
                if bd(x) and bd(y): continue
                E.append((x,y))
    # plane wave part of T alone
    def hs():
        tot=0.0
        edges_at={}
        for n,(x,y) in enumerate(E):
            edges_at.setdefault(x,[]).append(n); edges_at.setdefault(y,[]).append(n)
        for (x,y) in E:
            rx=M.get(x,{}); ry=M.get(y,{})
            if not rx and not ry: continue
            keys=set(rx)|set(ry)
            D={k:ry.get(k,0)-rx.get(k,0) for k in keys}
            seen=set()
            for k in keys:
                for n in edges_at.get(k,()):
                    if n in seen: continue
                    seen.add(n); a_,b_=E[n]
                    z=D.get(b_,0)-D.get(a_,0); tot+=abs(z)**2
        return tot
    T1=hs()
    kk={}
    for (x,y) in E:
        k=h_of(x,y)+(M.get(x,{}).get(y,0j)).imag/lam if x in M else h_of(x,y)
        if abs(k)>1e-15:
            assert not (x[0] in (0,s) or x[1] in (0,s) or y[0] in (0,s) or y[1] in (0,s)) or abs(k)<1e-13,(x,y,k)
            kk[x,y]=k
    for (x,y),k in kk.items():
        A=lam*abs(k)
        for p,r,v in ((x,x,A),(y,y,A),(x,y,-1j*lam*k),(y,x,1j*lam*k)):
            row=M.setdefault(p,{}); row[r]=row.get(r,0)+v
    err=max(abs((M.get(x,{}).get(y,0j)).imag+lam*h_of(x,y)) for (x,y) in E)
    T2=hs()
    print("s=%d lam=%.3f  max_e |Q_e/i + lam h_e| = %.2e   ||T_planewaves||^2/lam=%.4g   ||T_total||^2/lam=%.4g   #k_e!=0: %d  (%.0fs)"%(s,lam,err,T1/lam,T2/lam,len(kk),time.time()-t0),flush=True)
for s in (32,64,128): total(s)
