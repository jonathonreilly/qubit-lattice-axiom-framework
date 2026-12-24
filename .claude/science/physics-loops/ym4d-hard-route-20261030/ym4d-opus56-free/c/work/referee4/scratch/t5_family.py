# Test 5: explicit construction of the family of Proposition B.3 for s = 64, 128, 256, 512
#  - Im sum_i f_i(x) conj f_i(y) = -lambda (h_e - k_e): sizes of k_e, vanishing at the boundary, the two sums of (iv)
#  - ||T||^2 / lambda, sum of minima / lambda
import math, sys, time
pi=math.pi
def bump(t):
    if t<=0: return 0.0
    if t>=1: return 1.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); return a/(a+b)
def dbump(t):
    if t<=0 or t>=1: return 0.0
    a=math.exp(-1/t); b=math.exp(-1/(1-t)); da=a/t**2; db=-b/(1-t)**2
    return (da*(a+b)-a*(da+db))/(a+b)**2
def eta(t):
    return 0.5*bump((t-.2)/.2) if t<=.5 else 1-0.5*bump((.8-t)/.2)
def deta(t):
    return 0.5*dbump((t-.2)/.2)/.2 if t<=.5 else 0.5*dbump((.8-t)/.2)/.2
# profile f in F: generic theta_beta plus an f_iota-like piece
B={(0,0):0.3,(1,0):-1.0,(0,1):0.7,(1,1):1.4}
def f(z):
    e1,e2=eta(z[0]),eta(z[1])
    return (B[0,0]*(1-e1)*(1-e2)+B[1,0]*e1*(1-e2)+B[0,1]*(1-e1)*e2+B[1,1]*e1*e2)
def df(m,z):
    e1,e2=eta(z[0]),eta(z[1]); d1,d2=deta(z[0]),deta(z[1])
    if m==0: return d1*((B[1,0]-B[0,0])*(1-e2)+(B[1,1]-B[0,1])*e2)
    return d2*((B[0,1]-B[0,0])*(1-e1)+(B[1,1]-B[1,0])*e1)
def whitney(s):
    out=[]
    def dist(x,y,j): return min(x,y,s-x-j,s-y-j)
    def rec(x,y,j):
        if x>=s or y>=s: return
        if x+j<=s and y+j<=s and dist(x,y,j)>=2**.5*j: out.append((x,y,j)); return
        if j<=8 : 
            return        # smaller squares are not used
        h=j//2
        for a in (0,h):
            for b in (0,h): rec(x+a,y+b,h)
    J=1
    while J<s: J*=2
    rec(0,0,J); return out
def small_whitney(s):
    """all squares including those with side <8 (needed for the partition of unity)"""
    out=[]
    def dist(x,y,j): return min(x,y,s-x-j,s-y-j)
    def rec(x,y,j,dep):
        if x>=s or y>=s: return
        if dist(x,y,j)>=2**.5*j: out.append((x,y,j)); return
        if j<=0.25: return
        h=j/2
        for a in (0,h):
            for b in (0,h): rec(x+a,y+b,h,dep+1)
    J=1
    while J<s: J*=2
    rec(0.0,0.0,float(J),0); return out
def cut(u,r1,r2):  # u=|x-c|/(j/2): 1 for u<=r1, 0 for u>=r2
    return 1-bump((u-r1)/(r2-r1))
def psi(q,x):  # bump =1 on q, support (9/8)q
    X,Y,j=q; cx,cy=X+j/2,Y+j/2
    return cut(abs(x[0]-cx)/(j/2),1,9/8)*cut(abs(x[1]-cy)/(j/2),1,9/8)
def chi(q,x):
    X,Y,j=q; cx,cy=X+j/2,Y+j/2
    return cut(abs(x[0]-cx)/(j/2),9/8,5/4)*cut(abs(x[1]-cy)/(j/2),9/8,5/4)
def run(s,doT):
    t0=time.time(); lam=math.log(s)
    allq=small_whitney(s); used=[q for q in allq if q[2]>=8]
    cnt={}
    for q in used: cnt[q[2]]=cnt.get(q[2],0)+1
    # normalisation Psi(x)=sum_q psi_q(x) on lattice points
    Psi={}
    for q in allq:
        X,Y,j=q; r=j/16+1e-9
        for a in range(math.ceil(X-r),math.floor(X+j+r)+1):
            for b in range(math.ceil(Y-r),math.floor(Y+j+r)+1):
                v=psi(q,(a,b))
                if v: Psi[(a,b)]=Psi.get((a,b),0)+v
    ImM={}   # Im sum_i f_i(x) conj f_i(y) on oriented edges, sum over the plane wave families
    T2=0.0; shells=[]
    Gcache={}
    for q in used:
        X,Y,j=q; j=int(j)
        lamq=j*sum((max(abs(p1),abs(p2)))**-3*math.sin(2*pi*p1/(16*j)) for p1 in range(1,j+1) for p2 in range(-j,j+1))
        a=lam*j/(lamq*s)
        pts=[(x,y) for x in range(int(X)-j//8-1,int(X)+j+j//8+2) for y in range(int(Y)-j//8-1,int(Y)+j+j//8+2)]
        ph={}
        for m in (0,1):
            for sg in (1,-1):
                d={}
                for x in pts:
                    c=chi(q,x)
                    if c: d[x]=0.5*(c+sg*psi(q,x)/Psi[x]*df(m,(x[0]/s,x[1]/s)))
                ph[m,sg]=d
        # sum over p for nearest neighbours: Im f_x conj f_y = -a|p|^-3 phi phi sin(kappa.e_i)
        for m in (0,1):
            for sg in (1,-1):
                d=ph[m,sg]
                for i in (0,1):
                    if i==m: coef=-a*sg*lamq/j          # sum over ±p_m>0
                    else: coef=0.0                        # antisymmetry p_i -> -p_i (exact)
                    if coef:
                        for x,v in d.items():
                            y=(x[0]+(i==0),x[1]+(i==1))
                            if y in d: ImM[x,i]=ImM.get((x,i),0)+coef*v*d[y]
        shells.append((q,a,ph))
    # remainder k_e
    kmax={}; sumk2=0; sumkd=0; bd=0; ks={}; C1=0
    for x0 in range(s+1):
        for x1 in range(s+1):
            for i in (0,1):
                y=(x0+(i==0),x1+(i==1))
                if y[0]>s or y[1]>s: continue
                bx=x0 in (0,s) or x1 in (0,s); by=y[0] in (0,s) or y[1] in (0,s)
                if bx and by: continue          # not in E_Q
                h=f((y[0]/s,y[1]/s))-f((x0/s,x1/s))
                k=h+ImM.get(((x0,x1),i),0)/lam   # Q_e = i ImM = -i lam (h-k)
                if bx or by: bd=max(bd,abs(k)); continue
                z=((x0+y[0])/2,(x1+y[1])/2); de=min(z[0],z[1],s-z[0],s-z[1])
                ks[(x0,x1),i]=k; sumk2+=k*k; sumkd+=abs(k)*de; C1=max(C1,abs(k)*s*max(1,de*de))
    # sums over the family: minima.  shells |p|=r: number 2r+1 in p1=r.. ; total number with ±p_m>0 is (|p|=r): (8r)/2-ish
    # sup norm^2 = a r^-3 max phi^2 ; ||df||^2 <= 2 a r^-3 (sum|dphi|^2 + max.. ) computed exactly per shell with p on the axis/diagonal
    res=dict(s=s,nq=cnt,bd=bd,C1=C1,sumk2_s=sumk2*s,sumkd=sumkd)
    Smin=0.0; info=[]
    for (q,a,ph) in shells:
        j=int(q[2]); sup=max(max(abs(v) for v in d.values()) for d in ph.values())**2
        # Dirichlet: ||d(phi e^{ikx})||^2 <= 2||dphi||^2+2 (|k|^2) ||phi||^2
        best=(0.0,0.0)
        for d in ph.values():
            n2=sum(v*v for v in d.values()); g2=0
            for x,v in d.items():
                for y in ((x[0]+1,x[1]),(x[0],x[1]+1)): g2+=(d.get(y,0)-v)**2
                for y in ((x[0]-1,x[1]),(x[0],x[1]-1)):
                    if y not in d: g2+=v*v
            best=max(best,(n2/j/j,g2))
        info.append((q,a,sup,best))
    for (q,a,sup,(n2,g2)) in info:
        for (q2,a2,sup2,(n22,g22)) in info:
            # neighbours: supports (5/4)q within distance 1
            gapx=max(q[0]-q[2]/8-(q2[0]+q2[2]*9/8),q2[0]-q2[2]/8-(q[0]+q[2]*9/8))
            gapy=max(q[1]-q[2]/8-(q2[1]+q2[2]*9/8),q2[1]-q2[2]/8-(q[1]+q[2]*9/8))
            if gapx>1 or gapy>1: continue
            j,j2=int(q[2]),int(q2[2])
            for r in range(1,j+1):
                Nr=4*4*r   # number of (m,±,p) with |p|=r is at most 4*(8r/2)
                su=a*r**-3*sup; D=a*r**-3*(2*g2+2*2*(2*pi*r/16)**2*n2)
                for r2 in range(1,j2+1):
                    N2=4*4*r2
                    su2=a2*r2**-3*sup2; D2=a2*r2**-3*(2*g22+4*(2*pi*r2/16)**2*n22)
                    Smin+=Nr*N2*min(su*D2,su2*D)
    res['Smin/lam']=Smin/lam
    if doT:
        # ||T_q||^2 with the kernel M_q(x,y)=sum_groups phi(x)phi(y)G(x-y)
        done={}
        for (q,a,ph) in shells:
            j=int(q[2])
            if j not in Gcache:
                G={}
                R=j+2*(j//8)+4
                # G_{m,+}(r)=sum_{p_m>0}|p|^-3 e^{i kappa r}; G_{m,-}=conj. factorised over shells: direct sum with tables
                tab=[[complex(math.cos(2*pi*p*r/(16*j)),math.sin(2*pi*p*r/(16*j))) for r in range(-R,R+1)] for p in range(-j,j+1)]
                G0={}
                for r1 in range(-R,R+1):
                    e1=[tab[p+j][r1+R] for p in range(-j,j+1)]
                    # inner sums over p2 for each |p2| with cumulative trick
                    for r2 in range(-R,R+1):
                        c=[tab[p+j][r2+R].real for p in range(0,j+1)]
                        # sum_{p2} |p|^-3 e^{i p2 r2} = p1^-3 (1+2 sum_{p2<=p1} c) + 2 sum_{p2>p1} p2^-3 c
                        cum=[c[0]]; 
                        for p in range(1,j+1): cum.append(cum[-1]+2*c[p])
                        tail=[0.0]*(j+2)
                        for p in range(j,0,-1): tail[p]=tail[p+1]+2*c[p]*p**-3
                        G0[r1,r2]=sum(e1[p+j]*(p**-3*cum[p]+tail[p+1]) for p in range(1,j+1))
                Gcache[j]=G0
            G0=Gcache[j]
            # by the symmetry of the construction only representative squares are computed: use |centre| classes
            key=(j,)+tuple(sorted((min(q[0],s-q[0]-j),min(q[1],s-q[1]-j)))) if False else (j,q[0],q[1])
            pts=sorted(set().union(*[set(d) for d in ph.values()]))
            P=sorted(set(pts)|{(x[0]-1,x[1]) for x in pts}|{(x[0],x[1]-1) for x in pts})
            ed=[(x,(x[0]+1,x[1])) for x in P]+[(x,(x[0],x[1]+1)) for x in P]
            pset=set(pts); ed=[e for e in ed if e[0] in pset or e[1] in pset]
            allp=sorted({x for e in ed for x in e}); ix={x:n for n,x in enumerate(allp)}
            # M rows
            ph0p=[ph[0,1].get(x,0.0) for x in allp]; ph0m=[ph[0,-1].get(x,0.0) for x in allp]
            ph1p=[ph[1,1].get(x,0.0) for x in allp]; ph1m=[ph[1,-1].get(x,0.0) for x in allp]
            n=len(allp); M=[]
            for u in range(n):
                xu=allp[u]; row=[0j]*n
                a0,b0,a1,b1=ph0p[u],ph0m[u],ph1p[u],ph1m[u]
                if a0 or b0 or a1 or b1:
                    for v in range(n):
                        c0,d0,c1,d1=ph0p[v],ph0m[v],ph1p[v],ph1m[v]
                        if c0 or d0 or c1 or d1:
                            xv=allp[v]; g=G0[xu[0]-xv[0],xu[1]-xv[1]]; g1=G0[xu[1]-xv[1],xu[0]-xv[0]]
                            row[v]=a*((a0*c0+b0*d0)*g.real+(a1*c1+b1*d1)*g1.real+1j*((a0*c0-b0*d0)*g.imag+(a1*c1-b1*d1)*g1.imag))
                M.append(row)
            E=[(ix[e[0]],ix[e[1]]) for e in ed]
            t2=0.0
            for (x,y) in E:
                rx,ry=M[x],M[y]
                D=[p-r for p,r in zip(ry,rx)]
                for (u,v) in E:
                    z=D[v]-D[u]; t2+=z.real*z.real+z.imag*z.imag
            T2+=t2
        res['sum||T_q||^2/lam']=T2/lam
    res['time']=round(time.time()-t0,1)
    return res
for s,doT in ((64,True),(128,len(sys.argv)>1),(256,False),(512,False)):
    r=run(s,doT); print(r); sys.stdout.flush()
